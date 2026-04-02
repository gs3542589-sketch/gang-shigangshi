import json
import urllib.request

host = "38.165.43.138"
token = "change-me-admin-token"

def api_get(path):
    req = urllib.request.Request(
        f"http://{host}:4000{path}",
        headers={"Authorization": f"Bearer {token}"}
    )
    return json.loads(urllib.request.urlopen(req, timeout=5).read().decode())

def api_post(path, data):
    body = json.dumps(data).encode()
    req = urllib.request.Request(
        f"http://{host}:4000{path}",
        data=body,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    )
    return json.loads(urllib.request.urlopen(req, timeout=10).read().decode())

# Get current sites
sites = api_get("/api/sites")
print(f"Current sites: {len(sites)}")

# Add hytriu as new site
site = api_post("/api/sites", {
    "name": "海翠鸟-月订阅",
    "url": "https://llm.hytriu.cn",
    "platform": "openai",
    "status": "active",
    "isPinned": True,
    "globalWeight": 1
})
site_id = site["id"]
print(f"Added site: ID={site_id}, name={site['name']}")

# Add account
account = api_post("/api/accounts", {
    "siteId": site_id,
    "mode": "token",
    "accessToken": "sk-xGkioqIKsJcjXHgENVSV0Mq030elZQ5x5l3eQZg7IPaVzpQ8",
    "username": "",
    "password": ""
})
account_id = account["id"]
print(f"Added account: ID={account_id}")

# Add route for MiniMax-M2.7-highspeed
for model_pattern in ["MiniMax-M2.7-highspeed", "MiniMax-M2.5-highspeed"]:
    route = api_post("/api/routes", {
        "modelPattern": model_pattern,
        "displayName": model_pattern,
        "routeMode": "pattern",
        "routingStrategy": "weighted",
        "enabled": True,
        "channels": [{
            "accountId": account_id,
            "sourceModel": model_pattern,
            "priority": 0,
            "weight": 10,
            "enabled": True
        }]
    })
    print(f"Added route: ID={route['id']}, pattern={route['modelPattern']}")

print("\n=== Test proxy ===")
proxy_token = "new-proxy-token-12345678901234567890"
for model in ["MiniMax-M2.7-highspeed", "MiniMax-M2.5-highspeed"]:
    req_data = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "say hi"}],
        "max_tokens": 10
    }).encode()

    req = urllib.request.Request(
        f"http://{host}:4000/v1/chat/completions",
        data=req_data,
        headers={"Authorization": f"Bearer {proxy_token}", "Content-Type": "application/json"}
    )
    try:
        resp = urllib.request.urlopen(req, timeout=15)
        result = json.loads(resp.read().decode())
        content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
        print(f"OK: {model} -> {content}")
    except Exception as e:
        print(f"FAIL: {model} -> {str(e)[:60]}")
