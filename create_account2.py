import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Try with accessToken field
account_data = json.dumps({
    "siteId": 8,
    "mode": "token",
    "accessToken": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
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
