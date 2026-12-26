# Records a walkthrough of the running NovaStore app. Usage: record_store.py URL OUTDIR
import sys, glob
from playwright.sync_api import sync_playwright
url, out = sys.argv[1], sys.argv[2]
S={'width':1280,'height':720}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-proxy-server'] if len(sys.argv)>3 else [])
    c=b.new_context(viewport=S,record_video_dir=out,record_video_size=S); g=c.new_page()
    w=lambda s:g.wait_for_timeout(int(s*1000))
    def click(l,s=1.5): l.hover(); w(.4); l.click(); w(s)
    def typ(sel,t):
        g.fill(sel,''); g.locator(sel).press_sequentially(t,delay=45); w(.4)
    g.goto(url,wait_until='domcontentloaded'); g.get_by_text('API Connected').wait_for(timeout=60000); w(4)
    for _ in range(5): g.mouse.wheel(0,220); w(.6)
    w(1); g.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); w(1.5)
    pills=g.locator('.category-pills [role=tab], .category-pills button')
    click(pills.nth(1),2); click(pills.nth(0),1.5)
    click(g.get_by_role('button',name='Sign In'),1)
    typ('#auth-email','roman.fatima@students.au.edu.pk'); typ('#auth-password','student2026')
    click(g.locator('form button[type=submit]').last,1); g.get_by_role('button',name='Roman').wait_for(timeout=15000); w(2)
    click(g.get_by_role('button',name='View details for').first,3)
    click(g.get_by_label('Close product modal'),1)
    cards=g.locator('button.btn-primary:near(button[aria-label^="View details"],60)')
    add=g.locator('button[aria-label^="View details"] + button')
    click(add.nth(0),2); click(add.nth(1),2)
    click(g.locator('.cart-btn'),2); click(g.get_by_label('Increase quantity').first,2)
    g.get_by_placeholder('Promo code (AU2026)').press_sequentially('AU2026',delay=80); w(.5)
    click(g.locator('.drawer form button[type=submit]'),2.5)
    click(g.locator('.drawer .btn-primary').last,1.5)
    typ('#checkout-name','Roman Fatima'); typ('#checkout-email','roman.fatima@students.au.edu.pk')
    typ('#checkout-phone','03001234567'); typ('#checkout-address','House 1, Street 2, E-9'); typ('#checkout-city','Islamabad')
    click(g.locator('.modal form button[type=submit]'),1); g.get_by_text('Order Confirmed').wait_for(timeout=15000); w(4)
    click(g.get_by_role('button',name='Continue Shopping'),1.5)
    click(g.get_by_role('button',name='Orders'),4); click(g.get_by_label('Close orders modal'),1.5)
    g.screenshot(path=out+'/last.png')
    c.close(); b.close()
print(glob.glob(out+'/*.webm'))
