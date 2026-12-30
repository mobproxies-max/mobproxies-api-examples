"""Give all your proxies the same fingerprint, DNS and IP timer."""
from mobproxies import MobProxies

FINGERPRINT = "windows"  # windows, apple, android or linux: the same system as in your browser profile
DNS = ["1.1.1.1", "8.8.8.8"]  # an empty list is the DNS of the carrier
TIMER = 0  # 600 is a new IP every 10 minutes, 0 is off. With the timer on, the API does not change the IP

api = MobProxies()
for proxy in api.proxies():
    api.set(proxy["id"], "fingerprint", {"fingerprint": FINGERPRINT})
    api.set(proxy["id"], "dns", {"dns": DNS})
    api.set(proxy["id"], "rotation-timer", {"seconds": TIMER})
    print("Done:", proxy["name"] or proxy["id"])
