import { createHmac } from 'crypto';

const SECRET_NAMES = ['JWT_SECRET', 'JWT_REFRESH_SECRET', 'API_WRITE_KEY'];

/**
 * On a hosted server (DATABASE_URL is set) never fall back to the default secrets in
 * the source code. Any secret that was not provided is derived from the private
 * database URL, so it is strong, stays the same after a restart and is never stored.
 */
export function applyHostedSecrets(env: NodeJS.ProcessEnv = process.env): void {
  if (!env.DATABASE_URL) return;
  for (const name of SECRET_NAMES) {
    env[name] ??= createHmac('sha256', env.DATABASE_URL).update(name).digest('hex');
  }
}
