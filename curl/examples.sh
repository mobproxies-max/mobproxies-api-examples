#!/usr/bin/env bash
# The main requests of the MobProxies API. Usage: MOBPROXIES_API_KEY=... bash examples.sh ord_1a2b3c4d5e6f7081
# The ID of a proxy is in the list below and in the dashboard, section My Proxies.
set -euo pipefail

API=https://mobproxies.com/api/v1
KEY="x-api-key: $MOBPROXIES_API_KEY"
JSON='Content-Type: application/json'

echo '# Prices and free proxies (works without a key)'
curl -sS "$API/plans"; echo

echo '# Your proxies'
curl -sS -H "$KEY" "$API/orders"; echo

ID=${1:?give the ID of a proxy to go on}

echo '# IP timer: a new IP every 10 minutes, then off'
curl -sS -H "$KEY" -H "$JSON" -d '{"seconds":600}' "$API/orders/$ID/rotation-timer"; echo
curl -sS -H "$KEY" -H "$JSON" -d '{"seconds":0}' "$API/orders/$ID/rotation-timer"; echo

echo '# A personal link: it changes the IP without a key, so keep it private'
curl -sS -H "$KEY" "$API/orders/$ID/rotate-link"; echo

echo '# Change the IP now'
curl -sS -X POST -H "$KEY" "$API/orders/$ID/rotate"; echo

# Set PROXY to USER:PASSWORD@HOST:PORT from the list to try both protocols on the same port.
if [ -n "${PROXY:-}" ]; then
  echo '# The IP that websites see, over HTTP and over SOCKS5'
  curl -sS -x "http://$PROXY" https://api.ipify.org; echo
  curl -sS -x "socks5h://$PROXY" https://api.ipify.org; echo
fi
