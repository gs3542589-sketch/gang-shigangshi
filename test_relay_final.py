import requests
import json

RELAY = "http://38.165.43.138:3000"
TOKEN = "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee"

r = requests.post(
    f"{RELAY}/v1/chat/completions",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {TOKEN}"
    },
    json={
        "model": "gpt-5.4",
        "messages": [{"role": "user", "content": "你好，中转站连通了吗？"}],
        "max_tokens": 50
    },
    timeout=30
)
print(f"Status: {r.status_code}")
print(f"Response: {r.text[:500]}")
