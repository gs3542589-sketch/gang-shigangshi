import json
import urllib.request

host = "38.165.43.138"
admin_token = "change-me-admin-token"

# Get full route details for route 4 (gpt-5.4)
req = urllib.request.Request(
    f"http://{host}:4000/api/routes/4",
    headers={"Authorization": f"Bearer {admin_token}"}
)
try:
    resp = urllib.request.urlopen(req, timeout=5)
    route = json.loads(resp.read().decode())
    print("Route 4 (gpt-5.4) details:")
    print(json.dumps(route, indent=2, ensure_ascii=False)[:2000])
except Exception as e:
    print(f"Error: {e}")

# Try to refresh the route/account
print("\n=== Try refresh ===")
try:
    req2 = urllib.request.Request(
        f"http://{host}:4000/api/routes/4/refresh",
        method="POST",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    resp2 = urllib.request.urlopen(req2, timeout=10)
    print("Refresh response:", resp2.read().decode()[:500])
except Exception as e:
    print(f"Refresh error: {e}")

# Try to get the models for site 8 via the One API endpoint
print("\n=== Test One API models directly from Metapi container ===")
import paramiko
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Test if one-api is reachable from metapi container
stdin, stdout, stderr = client.exec_command("docker exec metapi curl -s --max-time 5 'http://host.docker.internal:3000/v1/models' -H 'Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee' 2>&1 | head -c 500")
print("One API models from container:", stdout.read().decode().strip())

client.close()
