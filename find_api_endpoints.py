import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Try different API endpoints to find the right one for adding sites
endpoints = [
    "/api/sites",
    "/api/site/add",
    "/api/sites/add",
    "/api/admin/sites",
    "/api/v1/sites",
]

for ep in endpoints:
    try:
        req = urllib.request.Request(
            f"http://{host}:4000{ep}",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        resp = urllib.request.urlopen(req, timeout=3)
        print(f"GET {ep}: {resp.status} - {resp.read().decode()[:200]}")
    except Exception as e:
        print(f"GET {ep}: {str(e)[:60]}")
