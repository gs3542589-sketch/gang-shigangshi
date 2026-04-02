import requests
import json

BASE = "http://38.165.43.138:3000"
s = requests.Session()
s.post(f"{BASE}/api/user/login", json={"username": "root", "password": "XucatRoot2026!"})

# Update channel to ensure it's available
r = s.put(f"{BASE}/api/channel/1", json={
    "name": "公益站API",
    "type": 1,
    "key": "sk-Nnp5o3thbtfBURej1kfHkkwzAIhmUQhyUeA7QgqScbVyrr3Y",
    "base_url": "https://api.chengmo.cc.cd",
    "models": "gpt-5.4,gpt-5.4-mini,gpt-5.2,gpt-5.2-codex",
    "model_mapping": "",
    "system_prompt": "",
    "is_available": True,
    "priority": 1,
    "group": "default"
})
print(f"Update: {r.status_code} {r.text[:200]}")

# Now test relay
print("\n=== Testing relay ===")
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
print(f"Relay test: {test.status_code}")
print(test.text[:200])
