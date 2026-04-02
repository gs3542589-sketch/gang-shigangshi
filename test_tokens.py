import json
import urllib.request

host = "38.165.43.138"
# Try with the new proxy token as both admin and proxy
# (the log showed the new token being used in the curl example)
admin_token = "EUYjbqByO2lLVFVRTrt2Uf8tDb2GnpzLg9yPQj9h0Zs"
proxy_token = "YvKNiwC7Ey5PDEZdKSxH0_WnyRrzbE1dwJL9T0_u4Go"

# Test with correct Bearer prefix
for token_name, token in [("admin", admin_token), ("proxy", proxy_token)]:
    print(f"\nTesting {token_name} token: {token[:20]}...")
    req = urllib.request.Request(
        f"http://{host}:4000/api/stats/dashboard",
        headers={"Authorization": f"Bearer {token}"}
    )
    try:
        resp = urllib.request.urlopen(req, timeout=5)
        print(f"  Admin API: {resp.status}")
    except Exception as e:
        print(f"  Admin API: {e}")
