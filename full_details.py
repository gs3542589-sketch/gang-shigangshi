import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Get full site 8 details
req = urllib.request.Request(
    f"http://{host}:4000/api/sites",
    headers={"Authorization": f"Bearer {admin_token}"}
)
resp = urllib.request.urlopen(req, timeout=5)
sites = json.loads(resp.read().decode())
site8 = next((s for s in sites if s['id'] == 8), None)
if site8:
    print("Site 8:")
    print(json.dumps(site8, indent=2, ensure_ascii=False))

# Get route 4 full details
print("\n=== Route 4 (gpt-5.4) ===")
req2 = urllib.request.Request(
    f"http://{host}:4000/api/routes",
    headers={"Authorization": f"Bearer {admin_token}"}
)
resp2 = urllib.request.urlopen(req2, timeout=5)
routes = json.loads(resp2.read().decode())
for r in routes:
    if r['id'] == 4:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        break

# Try to trigger balance refresh for site 8
print("\n=== Refresh site 8 balance ===")
try:
    req3 = urllib.request.Request(
        f"http://{host}:4000/api/sites/8/refresh",
        method="POST",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    resp3 = urllib.request.urlopen(req3, timeout=10)
    print("Refresh:", resp3.read().decode()[:200])
except Exception as e:
    print(f"Error: {e}")
