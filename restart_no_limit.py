import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Restart without memory limit
client.exec_command("docker stop metapi && docker rm metapi")
time.sleep(2)

cmd = (
    "docker run -d "
    "--name metapi "
    "--network=one-api_default "
    "-p 4000:4000 "
    "-e ADMIN_TOKEN=change-me-admin-token "
    "-e PROXY_TOKEN=YvKNiwC7Ey5PDEZdKSxH0_WnyRrzbE1dwJL9T0_u4Go "
    "-e TOKEN_MODE=uniform "
    "-e PORT=4000 "
    "1467078763/metapi:latest"
)
client.exec_command(cmd)
print("Restarted Metapi (no memory limit)")

time.sleep(5)

# Check if running
stdin, stdout, stderr = client.exec_command("docker ps --filter 'name=metapi' --format '{{.Names}} {{.Status}}'")
print("Status:", stdout.read().decode().strip())

# Check memory
stdin, stdout, stderr = client.exec_command("docker stats metapi --no-stream 2>&1")
print("Memory:", stdout.read().decode().strip())

# Test proxy quickly
stdin, stdout, stderr = client.exec_command(
    "curl -s --max-time 10 'http://localhost:4000/v1/chat/completions' "
    "-H 'Authorization: Bearer YvKNiwC7Ey5PDEZdKSxH0_WnyRrzbE1dwJL9T0_u4Go' "
    "-H 'Content-Type: application/json' "
    "-d '{\"model\":\"gpt-5.4\",\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}],\"max_tokens\":5}' 2>&1 | head -c 200"
)
print("Proxy test:", stdout.read().decode().strip()[:200])

client.close()
