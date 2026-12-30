# MobProxies API examples

English | [Русский](README.ru.md) | [Українська](README.uk.md)

Short programs for the API of [MobProxies](https://mobproxies.com), private 4G/LTE mobile proxies in Ukraine on the Kyivstar network. They get the list of your proxies, change the IP and open pages through a proxy.

## Quick start

Create an API key in the [dashboard](https://mobproxies.com/dashboard#api) and put it into the variable `MOBPROXIES_API_KEY`.

Linux, macOS:

```bash
export MOBPROXIES_API_KEY="mp_live_YOUR_KEY"
```

Windows PowerShell:

```powershell
$env:MOBPROXIES_API_KEY = "mp_live_YOUR_KEY"
```

Then run any example:

```bash
pip install -r python/requirements.txt
python python/change_ip.py

node node/change-ip.mjs
```

Python 3.9 or newer; Node.js 24.5 or newer; for Playwright, Google Chrome.

## Examples

| File | What it does |
|---|---|
| [`curl/examples.sh`](curl/examples.sh) | The main requests without a program: prices, list of proxies, IP timer, personal link, IP change, HTTP and SOCKS5 |
| [`python/change_ip.py`](python/change_ip.py) | Shows your proxies, changes the IP of the first one and opens a page through it |
| [`python/new_ip_every_n_pages.py`](python/new_ip_every_n_pages.py) | Opens a list of pages and takes a new IP after every few of them |
| [`python/same_settings_for_all.py`](python/same_settings_for_all.py) | Gives all your proxies the same fingerprint (p0f), DNS and IP timer |
| [`python/playwright_browser.py`](python/playwright_browser.py) | Opens a page in Google Chrome through a proxy with Playwright |
| [`node/change-ip.mjs`](node/change-ip.mjs) | The same as `change_ip.py`, in Node.js without extra packages |

The files `python/mobproxies.py` and `node/mobproxies.mjs` are a small client. You can copy it into your project.

## Good to know

- One proxy changes its IP at most once every 15 seconds. A request that comes earlier gets the error 429, and the examples wait and repeat it.
- If the carrier needs longer, the answer is `pending`. The examples then wait for the new IP themselves.
- An IP change closes the open connections of the proxy.
- While the IP timer is on, the API does not change the IP and answers 409.
- HTTP and SOCKS5 work on the same port.

## Keep the key private

The key manages all proxies of your account and sees their passwords. Do not write it in the code and do not publish it. It cannot spend your balance: buying and renewing are done only in the dashboard. If the key has leaked, revoke it in the dashboard.

## AI assistants

Claude, Cursor and VS Code can manage your proxies through our MCP server `https://mobproxies.com/mcp`. For example, in Claude Code:

```bash
claude mcp add --transport http mobproxies https://mobproxies.com/mcp --header "x-api-key: mp_live_YOUR_KEY"
```

Settings for the other programs are in the [MCP documentation](https://mobproxies.com/docs/mcp).

## Links

- [API documentation](https://mobproxies.com/docs/api)
- [OpenAPI description for Postman and code generators](https://mobproxies.com/openapi.json)
- [Guide: changing the IP of a mobile proxy by API](https://mobproxies.com/guides/mobile-proxy-rotation-api)

Questions: support@mobproxies.com

License: [MIT](LICENSE)
