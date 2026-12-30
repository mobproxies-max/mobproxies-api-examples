"""Show your proxies, change the IP of the first one and open a page through it."""
import requests

from mobproxies import MobProxies, through

api = MobProxies()
for proxy in api.proxies():
    print(proxy["id"], proxy["name"] or "(no name)", proxy["ip"], "online" if proxy["online"] else "offline")

proxy = api.first()
print("New IP:", api.change_ip(proxy["id"]))
print("Websites see:", requests.get("https://api.ipify.org", proxies=through(proxy), timeout=30).text)
