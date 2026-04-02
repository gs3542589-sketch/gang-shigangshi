import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Create a named volume for Metapi
stdin, stdout, stderr = client.exec_command("docker volume create metapi-data 2>&1")
print("Volume create:", stdout.read().decode().strip())

# Stop Metapi
stdin, stdout, stderr = client.exec_command("docker stop metapi 2>&1; echo stopped")
print("Stop:", stdout.read().decode().strip())

# Remove old container
stdin, stdout, stderr = client.exec_command("docker rm metapi 2>&1; echo removed")
print("Remove:", stdout.read().decode().strip())

time.sleep(2)

# Get One API container IP
stdin, stdout, stderr = client.exec_command(
    "docker inspect one-api --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'"
)
oneapi_ip = stdout.read().decode().strip()
print("One API IP:", oneapi_ip)

# Start Metapi with volume mount
cmd = (
    "docker run -d "
    "--name metapi "
    "--network=one-api_default "
    "-p 4000:4000 "
    "-v metapi-data:/app/data "
    "-e ADMIN_TOKEN=change-me-admin-token "
    "-e PROXY_TOKEN=new-proxy-token-12345678901234567890 "
    "-e TOKEN_MODE=uniform "
    "-e PORT=4000 "
    "1467078763/metapi:latest"
)
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip()
print("Start result:", result[:50])

time.sleep(5)

# Check status
stdin, stdout, stderr = client.exec_command("docker ps --filter 'name=metapi' --format '{{.Names}} {{.Status}}'")
print("Status:", stdout.read().decode().strip())

# Verify volume is mounted
stdin, stdout, stderr = client.exec_command("docker exec metapi ls -la /app/data/ 2>&1")
print("Volume contents:", stdout.read().decode().strip())

client.close()
