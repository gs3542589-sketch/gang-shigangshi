import requests
import json

BASE = "http://38.165.43.138:3000"
s = requests.Session()
s.post(f"{BASE}/api/user/login", json={"username": "root", "password": "XucatRoot2026!"})

# Find the correct channel update path
print("=== Testing channel update paths ===")
for path in ["/api/channel/1", "/channel/1", "/api/channel/update/1"]:
    r = s.put(f"{BASE}{path}", json={"name": "test"})
    print(f"PUT {path}: {r.status_code} - {r.text[:100]}")

# Check token info
print("\n=== Token list ===")
r = s.get(f"{BASE}/api/token")
data = r.json()
if data.get("success"):
    for t in data.get("data", []):
        print(f"  ID={t.get('id')} Name={t.get('name')} Key={t.get('key','N/A')[:20]} Group={t.get('group_name')}")

# Test relay
print("\n=== Relay test ===")
test = requests.post(
    f"{BASE}/v1/chat/completions",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee"
    },
    json={
        "model": "gpt-5.4",
        "messages": [{"role": "user", "content": "hi"}],
        "max_tokens": 10
    },
    timeout=30
)
print(f"Relay test: {test.status_code} {test.text[:300]}")
