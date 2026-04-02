import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Get site 8 details to see available endpoints
req = urllib.request.Request(
    f"http://{host}:4000/api/sites/8",
    headers={"Authorization": f"Bearer {admin_token}"}
)
try:
    resp = urllib.request.urlopen(req, timeout=5)
    site = json.loads(resp.read().decode())
    print("Site 8 details keys:", list(site.keys()))
    print("Site 8:", json.dumps(site, ensure_ascii=False, indent=2)[:1000])
except Exception as e:
    print("Error:", e)
    if hasattr(e, 'read'):
        print("Body:", e.read().decode()[:300])

# Try different account endpoints
print("\n=== Try account endpoints ===")
endpoints = [
    "/api/sites/8/account",
    "/api/sites/8/accounts",
    "/api/accounts",
    "/api/site/8/account",
    "/api/sites/8/token",
    "/api/sites/8/refresh",
]
for ep in endpoints:
    try:
        req = urllib.request.Request(
            f"http://{host}:4000{ep}",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        resp = urllib.request.urlopen(req, timeout=3)
        print(f"GET {ep}: {resp.status} - {resp.read().decode()[:100]}")
    except Exception as e:
        print(f"GET {ep}: {str(e)[:60]}")
