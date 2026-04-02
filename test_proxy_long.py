import json
import urllib.request
import threading
import time

host = "38.165.43.138"
proxy_token = "change-me-proxy-sk-token"

req_data = json.dumps({
    "model": "gpt-5.4",
    "messages": [{"role": "user", "content": "say hi"}],
    "max_tokens": 10
}).encode()

print("Testing proxy... (timeout 30s)")
start = time.time()

req = urllib.request.Request(
    f"http://{host}:4000/v1/chat/completions",
    data=req_data,
    headers={
        "Authorization": f"Bearer {proxy_token}",
        "Content-Type": "application/json"
    }
)

try:
    resp = urllib.request.urlopen(req, timeout=30)
    elapsed = time.time() - start
    result = json.loads(resp.read().decode())
    content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
    print(f"Success! Time: {elapsed:.1f}s")
    print(f"Response: {content}")
except Exception as e:
    elapsed = time.time() - start
    print(f"Failed after {elapsed:.1f}s: {e}")
    if hasattr(e, 'read'):
        error_body = e.read().decode()
        print(f"Error body: {error_body[:500]}")
