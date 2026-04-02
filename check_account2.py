import urllib.request, json
host = "38.165.43.138"
token = "change-me-admin-token"
req = urllib.request.Request(f"http://{host}:4000/api/accounts",
    headers={"Authorization": f"Bearer {token}"})
accounts = json.loads(urllib.request.urlopen(req, timeout=5).read().decode())
for a in accounts:
    print("Account keys:", list(a.keys()))
    print(json.dumps(a, indent=2, ensure_ascii=False)[:500])
