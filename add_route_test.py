import json
import urllib.request

host = "38.165.43.138"
token = "change-me-admin-token"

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
        "accountId": 1,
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
        print(e.read().decode()[:300])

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
