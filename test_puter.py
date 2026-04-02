import urllib.request
import json

# Test Puter.js API
print("=== Puter.js Free API ===")
base_url = "https://api.puter.com"

# Try the OpenAI-compatible endpoint
try:
    req_data = json.dumps({
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "say hi"}],
        "max_tokens": 10
    }).encode()
    
    req = urllib.request.Request(
        f"{base_url}/v1/chat/completions",
        data=req_data,
        headers={"Content-Type": "application/json"}
    )
    resp = urllib.request.urlopen(req, timeout=15)
    result = json.loads(resp.read().decode())
    content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
    print(f"SUCCESS! Response: {content}")
    print(f"Model: {result.get('model', '')}")
except Exception as e:
    print(f"Error: {e}")
    if hasattr(e, 'read'):
        try:
            print(f"Body: {e.read().decode()[:300]}")
        except:
            pass

# Also try without auth
print("\n=== Try Puter.js direct ===")
try:
    req = urllib.request.Request(
        f"{base_url}/v1/models",
        headers={"Content-Type": "application/json"}
    )
    resp = urllib.request.urlopen(req, timeout=10)
    data = json.loads(resp.read().decode())
    models = [m["id"] for m in data.get("data", [])]
    print(f"Models: {len(models)}")
    for m in models[:10]:
        print(f"  - {m}")
except Exception as e:
    print(f"Models error: {e}")
