import paramiko
import json
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check Metapi API docs/routes
stdin, stdout, stderr = client.exec_command("docker exec metapi curl -s http://localhost:4000/api/ 2>/dev/null | head -100")
print("API routes:", stdout.read().decode().strip())

# Try to get sites list
print("\n=== Get sites ===")
import urllib.request

admin_token = "change-me-admin-token"
try:
    req = urllib.request.Request(
        f"http://{host}:4000/api/sites/list",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    resp = urllib.request.urlopen(req, timeout=5)
    print("Sites:", resp.read().decode()[:500])
except Exception as e:
    print("Error:", e)

# Also try the One API endpoint directly
print("\n=== Test One API via Metapi proxy ===")
try:
    req_data = json.dumps({
        "model": "gpt-5.4",
        "messages": [{"role": "user", "content": "hi"}],
        "max_tokens": 10
    }).encode()
    req = urllib.request.Request(
        f"http://{host}:4000/v1/chat/completions",
        data=req_data,
        headers={
            "Authorization": "Bearer change-me-proxy-sk-token",
            "Content-Type": "application/json"
        }
    )
    resp = urllib.request.urlopen(req, timeout=10)
    result = json.loads(resp.read().decode())
    print("Response:", result.get("choices", [{}])[0].get("message", {}).get("content", ""))
    print("Model:", result.get("model", ""))
except Exception as e:
    print("Error:", e)

client.close()
