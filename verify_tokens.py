import json
import urllib.request

host = "38.165.43.138"
admin_token = "EUYjbqByO2lLVFVRTrt2Uf8tDb2GnpzLg9yPQj9h0Zs"
proxy_token = "YvKNiwC7Ey5PDEZdKSxH0_WnyRrzbE1dwJL9T0_u4Go"

# Test admin API
req = urllib.request.Request(
    f"http://{host}:4000/api/stats/dashboard",
    headers={"Authorization": f"Bearer {admin_token}"}
)
try:
    resp = urllib.request.urlopen(req, timeout=5)
    print("Admin API: OK")
except Exception as e:
    print(f"Admin API: FAIL - {e}")

# Test proxy with new token
req_data = json.dumps({
    "model": "gpt-5.4",
    "messages": [{"role": "user", "content": "say hi"}],
    "max_tokens": 10
}).encode()

req2 = urllib.request.Request(
    f"http://{host}:4000/v1/chat/completions",
    data=req_data,
    headers={
        "Authorization": f"Bearer {proxy_token}",
        "Content-Type": "application/json"
    }
)
try:
    resp2 = urllib.request.urlopen(req2, timeout=10)
    result = json.loads(resp2.read().decode())
    content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
    print(f"Proxy: OK - Response: {content}")
except Exception as e:
    print(f"Proxy: FAIL - {e}")
    if hasattr(e, 'read'):
        print(f"Body: {e.read().decode()[:200]}")
