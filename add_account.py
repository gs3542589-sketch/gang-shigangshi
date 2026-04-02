import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Add account (token) to site 8
account_data = json.dumps({
    "mode": "token",
    "token": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
    "username": "",
    "password": ""
}).encode()

req = urllib.request.Request(
    f"http://{host}:4000/api/sites/8/account",
    data=account_data,
    headers={
        "Authorization": f"Bearer {admin_token}",
        "Content-Type": "application/json"
    }
)

try:
    resp = urllib.request.urlopen(req, timeout=10)
    result = resp.read().decode()
    print("Account added:", result[:300])
except Exception as e:
    print("Add account error:", e)
    if hasattr(e, 'read'):
        print("Error body:", e.read().decode()[:300])

# Now try to get models from the new site
print("\n=== Get models from site 8 ===")
req2 = urllib.request.Request(
    f"http://{host}:4000/api/sites/8/models",
    headers={"Authorization": f"Bearer {admin_token}"}
)
try:
    resp2 = urllib.request.urlopen(req2, timeout=10)
    models = json.loads(resp2.read().decode())
    print(f"Models found: {len(models)}")
    for m in models[:10]:
        print(f"  - {m.get('id', m)}")
    if len(models) > 10:
        print(f"  ... and {len(models) - 10} more")
except Exception as e:
    print("Get models error:", e)
    if hasattr(e, 'read'):
        print("Error body:", e.read().decode()[:300])
