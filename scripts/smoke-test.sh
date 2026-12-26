#!/usr/bin/env bash
# Usage: smoke-test.sh API_URL FRONTEND_URL VERSION [--write]
# Waits for VERSION to be live, then checks the main features. --write also places a test order.
set -euo pipefail
API=$1; WEB=$2; VERSION=$3; MODE=${4:-}

wait_for() { # name, url, text
  for _ in $(seq 60); do
    if curl -s -m 20 "$2" | grep -qF "$3"; then echo "OK   $1"; return; fi
    sleep 10
  done
  echo "FAIL $1: '$3' not found at $2"; exit 1
}
wait_for "backend runs version $VERSION, database connected" "$API/health" "\"version\":\"$VERSION\""
wait_for "frontend runs version $VERSION" "$WEB/version.txt" "$VERSION"
wait_for "frontend page loads" "$WEB/" 'id="root"'
wait_for "frontend points to this backend" "$WEB/config.js" "$API"

curl -sf "$API/products" | jq -e '.count > 0' >/dev/null; echo "OK   products are listed"
code=$(curl -s -o /dev/null -w '%{http_code}' -X DELETE "$API/products/999999")
[ "$code" = 401 ] || { echo "FAIL product changes without a key returned $code, expected 401"; exit 1; }
echo "OK   product changes without a key are blocked"

if [ "$MODE" = "--write" ]; then
  json='Content-Type: application/json'
  token=$(curl -sf "$API/auth/login" -H "$json" -d '{"email":"roman.fatima@students.au.edu.pk","password":"student2026"}' | jq -r .data.accessToken)
  auth="Authorization: Bearer $token"
  curl -sf "$API/store/cart/items" -H "$auth" -H "$json" -d '{"productId":1,"quantity":1}' >/dev/null; echo "OK   login and add to cart"
  curl -sf "$API/store/orders" -H "$auth" -H "$json" \
    -d '{"fullName":"CI Test","email":"ci@example.com","phone":"03001234567","address":"Street 1","city":"Islamabad"}' | jq -e '.data.orderNumber' >/dev/null
  echo "OK   order placed"
fi
