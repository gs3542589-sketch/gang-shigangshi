import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Remove old container if exists
print("=== Cleanup old container ===")
stdin, stdout, stderr = client.exec_command("docker rm -f metapi 2>/dev/null; echo done")
print(stdout.read().decode().strip())

# Run Metapi with host network (so it can reach one-api at localhost:3000)
print("\n=== Start Metapi ===")
cmd = (
    "docker run -d "
    "--name metapi "
    "--network=host "
    "-e ADMIN_TOKEN=123456 "
    "-e METAPI_TOKEN=metapi123 "
    "-e TOKEN_MODE=uniform "
    "1467078763/metapi:latest"
)
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip() + stderr.read().decode().strip()
print("Result:", result or "started")

# Wait a bit for container to start
import time
time.sleep(3)

# Check if running
stdin, stdout, stderr = client.exec_command("docker ps --filter 'name=metapi' --format '{{.Names}}\t{{.Status}}'")
print("Metapi status:", stdout.read().decode().strip())

# Check ports
stdin, stdout, stderr = client.exec_command("ss -tlnp | grep -E '3001|3002' || netstat -tlnp 2>/dev/null | grep -E '3001|3002'")
print("Ports listening:", stdout.read().decode().strip() or "none")

# Check logs
stdin, stdout, stderr = client.exec_command("docker logs metapi --tail 20 2>&1")
print("Logs:", stdout.read().decode().strip())

client.close()
