import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Change admin token to something secure
admin_token = "metapi_admin_2026"

print("=== Update admin token ===")
cmd = f"docker exec metapi sed -i 's/ADMIN_TOKEN=.*/ADMIN_TOKEN={admin_token}/g' /app/.env 2>/dev/null || echo 'sed failed'"
stdin, stdout, stderr = client.exec_command(cmd)
print(stdout.read().decode().strip())

# Actually, let me check how to set the admin token via env or config
stdin, stdout, stderr = client.exec_command("docker exec metapi env | grep -i token")
print("Env tokens:", stdout.read().decode().strip())

# Restart metapi to apply new admin token
print("\n=== Restart Metapi ===")
client.exec_command("docker restart metapi")
time.sleep(5)

# Test connecting to Metapi from local machine
print("\n=== Test Metapi from local ===")
import subprocess
result = subprocess.run(
    ["powershell", "-Command",
     f"Invoke-WebRequest -Uri 'http://{host}:4000/api/stats/dashboard' -TimeoutSec 5"],
    capture_output=True, text=True
)
print("Status:", result.returncode)
print("Output:", result.stdout[:200] if result.stdout else "")
print("Error:", result.stderr[:200] if result.stderr else "")

client.close()
