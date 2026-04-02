import urllib.request, json
host = "38.165.43.138"
token = "change-me-admin-token"

# Check routes
req = urllib.request.Request(f"http://{host}:4000/api/routes",
    headers={"Authorization": f"Bearer {token}"})
routes = json.loads(urllib.request.urlopen(req, timeout=5).read().decode())
for r in routes:
    print(f"Route {r['id']}: pattern={r['modelPattern']}, channels={len(r.get('channels', []))}")
    if r.get('channels'):
        for ch in r['channels']:
            print(f"  Channel {ch['id']}: accountId={ch['accountId']}, enabled={ch['enabled']}, fail={ch['failCount']}")
            if ch.get('lastFailAt'):
                print(f"  Last fail: {ch['lastFailAt']}")

# Try a direct curl from the metapi container
import paramiko
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Check model discovery status
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi curl -s --max-time 8 "
    "'http://172.18.0.2:3000/v1/models' "
    "-H 'Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee' 2>&1 | head -c 100"
)
result = stdout.read().decode().strip()
print("\nModel discovery:", result[:100] if result else "(empty)")

# Check One API channel health in Metapi
stdin, stdout, stderr = client.exec_command(
    "docker logs metapi --tail 3 --since 2m 2>&1"
)
print("\nRecent logs:", stdout.read().decode().strip())

client.close()
