import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Force remove
stdin, stdout, stderr = client.exec_command("docker rm -f metapi 2>&1; echo done")
print("rm output:", stdout.read().decode().strip())

time.sleep(2)

# Fresh run without memory limit
cmd = (
    "docker run -d "
    "--name metapi "
    "--network=one-api_default "
    "-p 4000:4000 "
    "-e ADMIN_TOKEN=change-me-admin-token "
    "-e PROXY_TOKEN=new-proxy-token-12345678901234567890 "
    "-e TOKEN_MODE=uniform "
    "-e PORT=4000 "
    "1467078763/metapi:latest"
)
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip() + stderr.read().decode().strip()
print("Run result:", result[:100])

time.sleep(6)

# Check memory limit
stdin, stdout, stderr = client.exec_command("docker inspect metapi --format '{{.HostConfig.Memory}}'")
mem = stdout.read().decode().strip()
print("Memory limit:", mem if mem else "unlimited (0)")

# Quick test
stdin, stdout, stderr = client.exec_command(
    "curl -s --max-time 12 'http://localhost:4000/v1/chat/completions' "
    "-H 'Authorization: Bearer new-proxy-token-12345678901234567890' "
    "-H 'Content-Type: application/json' "
    "-d '{\"model\":\"gpt-5.4\",\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}],\"max_tokens\":5}' 2>&1 | head -c 300"
)
print("Proxy result:", stdout.read().decode().strip()[:300])

client.close()
