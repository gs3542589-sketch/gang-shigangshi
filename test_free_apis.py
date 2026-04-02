import urllib.request
import json

# Test popjane free API
print("=== popjane free API (free.v36.cm) ===")
try:
    # First get an API key - but we need to register, let's try with a test
    req = urllib.request.Request(
        "https://free.v36.cm/v1/models",
        headers={"Authorization": "Bearer test", "Content-Type": "application/json"}
    )
    resp = urllib.request.urlopen(req, timeout=10)
    data = json.loads(resp.read().decode())
    models = [m["id"] for m in data.get("data", [])]
    print(f"Models available: {len(models)}")
    for m in models[:10]:
        print(f"  - {m}")
except Exception as e:
    print(f"Error: {e}")
    if hasattr(e, 'read'):
        print(e.read().decode()[:200])

# Test without key (should return 401 but prove endpoint exists)
print("\n=== Test chat completions (without valid key) ===")
try:
    req_data = json.dumps({
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "say hi"}],
        "max_tokens": 10
    }).encode()
    req = urllib.request.Request(
        "https://free.v36.cm/v1/chat/completions",
        data=req_data,
        headers={"Authorization": "Bearer fake-key", "Content-Type": "application/json"}
    )
    resp = urllib.request.urlopen(req, timeout=10)
    print(f"Response: {resp.status}")
except Exception as e:
    print(f"Expected error: {str(e)[:80]}")
