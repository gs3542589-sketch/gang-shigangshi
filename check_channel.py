import requests
import json

BASE = "http://38.165.43.138:3000"
s = requests.Session()
s.post(f"{BASE}/api/user/login", json={"username": "root", "password": "XucatRoot2026!"})

# Check current channel 1
r = s.get(f"{BASE}/api/channel/1")
print(f"Channel 1: {r.status_code}")
data = r.json()
if data.get("success"):
    ch = data["data"]
    print(f"  name={ch.get('name')}")
    print(f"  base_url={ch.get('base_url')}")
    print(f"  key={ch.get('key','')[:20]}...")
    print(f"  models={ch.get('models')}")
    print(f"  model_mapping={repr(ch.get('model_mapping'))}")
    print(f"  type={ch.get('type')}")
    print(f"  is_available={ch.get('is_available')}")
