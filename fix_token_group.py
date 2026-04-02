import requests
import json

BASE = "http://38.165.43.138:3000"
s = requests.Session()
s.post(f"{BASE}/api/user/login", json={"username": "root", "password": "XucatRoot2026!"})

# Update channel using correct path
print("=== Updating channel ===")
r = s.put(f"{BASE}/channel/1", json={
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
print(f"Channel update: {r.status_code} {r.text[:200]}")

# Update token 1 to have group "default"
print("\n=== Updating token group ===")
r2 = s.put(f"{BASE}/token/1", json={
    "name": "我的中转站令牌",
    "status": 1,
    "group": "default"
})
print(f"Token update: {r2.status_code} {r2.text[:200]}")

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
print(f"Relay test: {test.status_code}")
print(test.text[:300])
