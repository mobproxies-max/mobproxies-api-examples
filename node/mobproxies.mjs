// A small client for the MobProxies API. Documentation: https://mobproxies.com/docs/api
import { setTimeout as sleep } from 'node:timers/promises';

const API = 'https://mobproxies.com/api/v1';

export async function call(method, path, body) {
  const answer = await fetch(API + path, {
    method,
    headers: { 'x-api-key': process.env.MOBPROXIES_API_KEY, 'Content-Type': 'application/json' },
    body: body && JSON.stringify(body),
  });
  const data = await answer.json();
  if (!answer.ok) throw Object.assign(new Error(`${answer.status}: ${data.error}`), { status: answer.status });
  return data;
}

/** Your working proxies with their address, login, current IP and settings. */
export const listProxies = async () => (await call('GET', '/orders')).orders;

/** Change the IP and return the new one. */
export async function changeIp(id) {
  const rotate = () => call('POST', `/orders/${id}/rotate`);
  const answer = await rotate().catch(async (error) => {
    if (error.status !== 429) throw error;
    await sleep(15_000); // one proxy changes its IP at most once every 15 seconds
    return rotate();
  });
  if (answer.status === 'done') return answer.ip;

  // The carrier needs longer than usual: look at the proxy until the change is over.
  for (let i = 0; i < 20; i++) {
    await sleep(3000);
    const proxy = await call('GET', `/orders/${id}`);
    if (proxy.rotation === 'ok') return proxy.ip;
    if (proxy.rotation === 'failed') break;
  }
  throw new Error('The IP could not be changed, try again a little later');
}
