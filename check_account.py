import urllib.request, json
host = "38.165.43.138"
token = "change-me-admin-token"
req = urllib.request.Request(f"http://{host}:4000/api/accounts",
    headers={"Authorization": f"Bearer {token}"})
accounts = json.loads(urllib.request.urlopen(req, timeout=5).read().decode())
for a in accounts:
    print("Account:", a["id"], "siteId:", a["siteId"], "mode:", a["mode"])
    print("  accessToken:", a.get("accessToken", ""))
    print("  apiToken:", a.get("apiToken", ""))
    print("  extraConfig:", a.get("extraConfig", ""))
    print("  status:", a["status"])
