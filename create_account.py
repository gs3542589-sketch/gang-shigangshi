import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Try creating an account directly
account_data = json.dumps({
    "siteId": 8,
    "mode": "token",
    "token": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
    "username": "",
    "password": ""
}).encode()

req = urllib.request.Request(
    f"http://{host}:4000/api/accounts",
    data=account_data,
    headers={
        "Authorization": f"Bearer {admin_token}",
        "Content-Type": "application/json"
    }
)

try:
    resp = urllib.request.urlopen(req, timeout=10)
    result = resp.read().decode()
    print("Account created:", result[:500])
except Exception as e:
    print("Create account error:", e)
    if hasattr(e, 'read'):
        print("Error body:", e.read().decode()[:500])

# Also try to check what site 8 looks like after adding
print("\n=== Get all accounts ===")
req2 = urllib.request.Request(
    f"http://{host}:4000/api/accounts",
    headers={"Authorization": f"Bearer {admin_token}"}
)
try:
    resp2 = urllib.request.urlopen(req2, timeout=5)
    accounts = json.loads(resp2.read().decode())
    print(f"Total accounts: {len(accounts)}")
    for a in accounts:
        print(f"  - {a.get('id')}: site={a.get('siteId')} mode={a.get('mode')}")
except Exception as e:
    print("Get accounts error:", e)
