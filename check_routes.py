import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Check routes/channels
routes_endpoints = ["/api/routes", "/api/channels", "/api/proxy/routes"]
for ep in routes_endpoints:
    try:
        req = urllib.request.Request(
            f"http://{host}:4000{ep}",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        resp = urllib.request.urlopen(req, timeout=5)
        data = json.loads(resp.read().decode())
        print(f"GET {ep}: {len(data)} items")
        for d in data[:5]:
            print(f"  {json.dumps(d, ensure_ascii=False)[:200]}")
    except Exception as e:
        print(f"GET {ep}: {e}")

# Check the site 8 account status
print("\n=== Site 8 Account ===")
req2 = urllib.request.Request(
    f"http://{host}:4000/api/accounts",
    headers={"Authorization": f"Bearer {admin_token}"}
)
resp2 = urllib.request.urlopen(req2, timeout=5)
accounts = json.loads(resp2.read().decode())
print(f"Total accounts: {len(accounts)}")
for a in accounts:
    print(f"  Account {a['id']}: siteId={a['siteId']}, status={a['status']}, balance={a.get('balance', 'N/A')}")
