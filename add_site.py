import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# First, get current sites to understand the format
req = urllib.request.Request(
    f"http://{host}:4000/api/sites",
    headers={"Authorization": f"Bearer {admin_token}"}
)
resp = urllib.request.urlopen(req, timeout=5)
sites = json.loads(resp.read().decode())
print(f"Current sites: {len(sites)}")
for s in sites:
    print(f"  - {s['id']}: {s['name']} ({s['platform']})")

# Add One API as a new site
one_api_data = json.dumps({
    "name": "One API 主站",
    "url": "http://127.0.0.1:3000",
    "platform": "one-api",
    "proxyUrl": "",
    "useSystemProxy": False,
    "customHeaders": None,
    "status": "active",
    "isPinned": True,
    "account": {
        "mode": "token",
        "token": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
        "username": "",
        "password": ""
    }
}).encode()

req_add = urllib.request.Request(
    f"http://{host}:4000/api/sites",
    data=one_api_data,
    headers={
        "Authorization": f"Bearer {admin_token}",
        "Content-Type": "application/json"
    }
)

try:
    resp_add = urllib.request.urlopen(req_add, timeout=10)
    result = resp_add.read().decode()
    print("\nAdd site response:", result[:500])
except Exception as e:
    print("\nAdd site error:", e)
    # Read error body
    if hasattr(e, 'read'):
        print("Error body:", e.read().decode()[:300])
