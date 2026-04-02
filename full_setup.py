import json
import urllib.request

host = "38.165.43.138"
token = "change-me-admin-token"

# Add One API site
site_data = json.dumps({
    "name": "One API 主站",
    "url": "http://172.18.0.2:3000",  # One API container IP in one-api_default network
    "platform": "one-api",
    "proxyUrl": "",
    "useSystemProxy": False,
    "customHeaders": None,
    "status": "active",
    "isPinned": True,
    "sortOrder": 1,
    "globalWeight": 1
}).encode()

req = urllib.request.Request(
    f"http://{host}:4000/api/sites",
    data=site_data,
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
)

try:
    resp = urllib.request.urlopen(req, timeout=10)
    site = json.loads(resp.read().decode())
    site_id = site["id"]
    print(f"Site added: ID={site_id}, name={site['name']}")
except Exception as e:
    print(f"Add site error: {e}")
    if hasattr(e, 'read'):
        print(e.read().decode()[:200])
    exit(1)

# Add account
account_data = json.dumps({
    "siteId": site_id,
    "mode": "token",
    "accessToken": "",
    "apiToken": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
    "username": "",
    "password": ""
}).encode()

req2 = urllib.request.Request(
    f"http://{host}:4000/api/accounts",
    data=account_data,
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
)

try:
    resp2 = urllib.request.urlopen(req2, timeout=10)
    account = json.loads(resp2.read().decode())
    print(f"Account added: ID={account['id']}, siteId={account['siteId']}")
    account_id = account["id"]
except Exception as e:
    print(f"Add account error: {e}")
    if hasattr(e, 'read'):
        print(e.read().decode()[:200])
    exit(1)

# Add route for gpt-5.4
route_data = json.dumps({
    "modelPattern": "gpt-5.4",
    "displayName": "GPT-5.4",
    "routeMode": "pattern",
    "modelMapping": None,
    "routingStrategy": "weighted",
    "enabled": True,
    "sourceRouteIds": [],
    "channels": [{
        "accountId": account_id,
        "sourceModel": "gpt-5.4",
        "priority": 0,
        "weight": 10,
        "enabled": True
    }]
}).encode()

req3 = urllib.request.Request(
    f"http://{host}:4000/api/routes",
    data=route_data,
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
)

try:
    resp3 = urllib.request.urlopen(req3, timeout=10)
    route = json.loads(resp3.read().decode())
    print(f"Route added: ID={route['id']}, pattern={route['modelPattern']}")
except Exception as e:
    print(f"Add route error: {e}")
    if hasattr(e, 'read'):
        print(e.read().decode()[:200])

# Test proxy
print("\n=== Test Proxy ===")
proxy_token = "change-me-proxy-sk-token"
req_data = json.dumps({
    "model": "gpt-5.4",
    "messages": [{"role": "user", "content": "say hi"}],
    "max_tokens": 10
}).encode()

req4 = urllib.request.Request(
    f"http://{host}:4000/v1/chat/completions",
    data=req_data,
    headers={
        "Authorization": f"Bearer {proxy_token}",
        "Content-Type": "application/json"
    }
)

try:
    resp4 = urllib.request.urlopen(req4, timeout=15)
    result = json.loads(resp4.read().decode())
    content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
    print(f"SUCCESS! Response: {content}")
    print(f"Model: {result.get('model', '')}")
except Exception as e:
    print(f"Proxy error: {e}")
    if hasattr(e, 'read'):
        print(e.read().decode()[:300])
