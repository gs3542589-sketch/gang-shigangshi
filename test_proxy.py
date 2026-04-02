import json
import urllib.request

host = "38.165.43.138"

# Test proxy with the default proxy token
proxy_token = "change-me-proxy-sk-token"

req_data = json.dumps({
    "model": "gpt-5.4",
    "messages": [{"role": "user", "content": "say hi in 3 words"}],
    "max_tokens": 20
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
    resp = urllib.request.urlopen(req, timeout=15)
    result = json.loads(resp.read().decode())
    content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
    model = result.get("model", "")
    print(f"Response: {content}")
    print(f"Model: {model}")
    print(f"Success! Metapi proxy is working!")
except Exception as e:
    print(f"Error: {e}")
    if hasattr(e, 'read'):
        error_body = e.read().decode()
        print(f"Error body: {error_body[:500]}")
