"""A small client for the MobProxies API. Documentation: https://mobproxies.com/docs/api"""
import os
import time

import requests

API = "https://mobproxies.com/api/v1"


class ApiError(Exception):
    def __init__(self, status, text):
        super().__init__(f"{status}: {text}")
        self.status = status


class MobProxies:
    def __init__(self, key=None):
        self.session = requests.Session()
        self.session.headers["x-api-key"] = key or os.environ["MOBPROXIES_API_KEY"]

    def call(self, method, path, body=None):
        answer = self.session.request(method, API + path, json=body, timeout=60)
        data = answer.json()
        if not answer.ok:
            raise ApiError(answer.status_code, data["error"])
        return data

    def proxies(self):
        """Your working proxies with their address, login, current IP and settings."""
        return self.call("GET", "/orders")["orders"]

    def first(self):
        proxies = self.proxies()
        if not proxies:
            raise SystemExit("There are no working proxies on this account")
        return proxies[0]

    def set(self, proxy_id, setting, body):
        """For example: set(proxy_id, "dns", {"dns": ["1.1.1.1"]})"""
        return self.call("POST", f"/orders/{proxy_id}/{setting}", body)

    def change_ip(self, proxy_id):
        """Change the IP and return the new one."""
        try:
            answer = self.call("POST", f"/orders/{proxy_id}/rotate")
        except ApiError as error:
            if error.status != 429:
                raise
            time.sleep(15)  # one proxy changes its IP at most once every 15 seconds
            answer = self.call("POST", f"/orders/{proxy_id}/rotate")
        if answer["status"] == "done":
            return answer["ip"]

        # The carrier needs longer than usual: look at the proxy until the change is over.
        for _ in range(20):
            time.sleep(3)
            proxy = self.call("GET", f"/orders/{proxy_id}")
            if proxy["rotation"] == "ok":
                return proxy["ip"]
            if proxy["rotation"] == "failed":
                break
        raise RuntimeError("The IP could not be changed, try again a little later")


def through(proxy):
    """The value of `proxies=` for the requests library."""
    return {"http": proxy["http"], "https": proxy["http"]}
