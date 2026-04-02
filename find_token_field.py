import json
import urllib.request

host = "38.165.43.138"
token = "change-me-admin-token"

# Try different field names for the token
for field_name in ["accessToken", "apiToken", "token", "api_key", "key"]:
    account_data = json.dumps({
        "siteId": 8,
        "mode": "token",
        field_name: "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
        "username": "",
        "password": ""
    }).encode()
    
    req = urllib.request.Request(
        f"http://{host}:4000/api/accounts",
        data=account_data,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
    )
    
    try:
        resp = urllib.request.urlopen(req, timeout=5)
        result = json.loads(resp.read().decode())
        print(f"Field '{field_name}': SUCCESS - account {result.get('id')}")
        print(f"Full: {json.dumps(result, ensure_ascii=False)[:200]}")
        break
    except Exception as e:
        err = e.read().decode()[:100] if hasattr(e, 'read') else str(e)[:60]
        print(f"Field '{field_name}': FAIL - {err}")
