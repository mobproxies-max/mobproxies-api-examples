// Show your proxies, change the IP of the first one and open a page through it. Needs Node.js 24.5 or newer.
import https from 'node:https';
import { text } from 'node:stream/consumers';
import { changeIp, listProxies } from './mobproxies.mjs';

async function main() {
  const proxies = await listProxies();
  for (const p of proxies) console.log(p.id, p.name || '(no name)', p.ip, p.online ? 'online' : 'offline');

  const [proxy] = proxies;
  if (!proxy) throw new Error('There are no working proxies on this account');
  console.log('New IP:', await changeIp(proxy.id));

  const agent = new https.Agent({ proxyEnv: { HTTPS_PROXY: proxy.http } });
  const page = await new Promise((resolve, reject) => {
    https.get('https://api.ipify.org', { agent }, resolve).on('error', reject);
  });
  console.log('Websites see:', await text(page));
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
