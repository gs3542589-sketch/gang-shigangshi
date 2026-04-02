import json
import urllib.request

host = "38.165.43.138"
proxy_token = "change-me-proxy-sk-token"

# Check cooldown status
req_data = json.dumps({
    "model": "gpt-5.4",
    "messages": [{"role": "user", "content": "say hi"}],
    "max_tokens": 10
}).encode()

req = urllib.request.Request(
    f"http://{host}:4000/v1/chat/completions",
    data=req_data,
    headers={
        "Authorization": f"Bearer {proxy_token}",
        "Content-Type": "application/json"
    }
)

try:
    resp = urllib.request.urlopen(req, timeout=10)
    result = json.loads(resp.read().decode())
    content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
    print(f"SUCCESS! Response: {content}")
    print(f"Model: {result.get('model', '')}")
except Exception as e:
    err_body = ""
    if hasattr(e, 'read'):
        err_body = e.read().decode()
    print(f"Error: {e}")
    if err_body:
        print(f"Body: {err_body[:300]}")
