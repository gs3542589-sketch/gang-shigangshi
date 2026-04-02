import json
import urllib.request
import time

host = "38.165.43.138"
admin_token = "change-me-admin-token"
proxy_token = "new-proxy-token-12345678901234567890"

def api_get(path):
    req = urllib.request.Request(
        f"http://{host}:4000{path}",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    return json.loads(urllib.request.urlopen(req, timeout=5).read().decode())

def api_post(path, data):
    body = json.dumps(data).encode()
    req = urllib.request.Request(
        f"http://{host}:4000{path}",
        data=body,
        headers={"Authorization": f"Bearer {admin_token}", "Content-Type": "application/json"}
    )
    return json.loads(urllib.request.urlopen(req, timeout=10).read().decode())

# Check current sites
sites = api_get("/api/sites")
print(f"Current sites: {len(sites)}")

# Add site
site = api_post("/api/sites", {
    "name": "One API",
    "url": "http://172.18.0.2:3000",
    "platform": "one-api",
    "status": "active",
    "isPinned": True,
    "globalWeight": 1
})
site_id = site["id"]
print(f"Added site: ID={site_id}")

# Add account
account = api_post("/api/accounts", {
    "siteId": site_id,
    "mode": "token",
    "accessToken": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
    "username": "",
    "password": ""
})
account_id = account["id"]
print(f"Added account: ID={account_id}")

# Add route
route = api_post("/api/routes", {
    "modelPattern": "gpt-5.4",
    "displayName": "GPT-5.4",
    "routeMode": "pattern",
    "routingStrategy": "weighted",
    "enabled": True,
    "channels": [{
        "accountId": account_id,
        "sourceModel": "gpt-5.4",
        "priority": 0,
        "weight": 10,
        "enabled": True
    }]
})
print(f"Added route: ID={route['id']}")

time.sleep(2)

# Test proxy
proxy_req = json.dumps({
    "model": "gpt-5.4",
    "messages": [{"role": "user", "content": "say hi"}],
    "max_tokens": 10
}).encode()

req = urllib.request.Request(
    f"http://{host}:4000/v1/chat/completions",
    data=proxy_req,
    headers={"Authorization": f"Bearer {proxy_token}", "Content-Type": "application/json"}
)
try:
    resp = urllib.request.urlopen(req, timeout=15)
    result = json.loads(resp.read().decode())
    content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
    print(f"\n✅ SUCCESS! Response: {content}")
    print(f"Model: {result.get('model', '')}")
except Exception as e:
    print(f"\n❌ Proxy error: {e}")
    if hasattr(e, 'read'):
        print(e.read().decode()[:300])
