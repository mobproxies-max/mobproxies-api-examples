"""Open a list of pages and take a new IP after every few of them."""
import time

import requests

from mobproxies import MobProxies, through

PAGES = [f"https://example.com/?page={n}" for n in range(1, 31)]
PAGES_PER_IP = 10

api = MobProxies()
proxy = api.first()

for number, url in enumerate(PAGES):
    if number and number % PAGES_PER_IP == 0:
        print("New IP:", api.change_ip(proxy["id"]))
    # Without a Session: connections opened before the change are closed together with the old IP.
    page = requests.get(url, proxies=through(proxy), timeout=30)
    print(page.status_code, url)
    time.sleep(1)  # do not load the website more than a person would
