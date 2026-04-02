import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Stop current container
print("Stopping Metapi...")
client.exec_command("docker stop metapi")
time.sleep(2)

# Remove old container
print("Removing old container...")
client.exec_command("docker rm metapi")

# Start new container with secure tokens
import secrets
new_proxy_token = secrets.token_urlsafe(32)
new_admin_token = secrets.token_urlsafe(32)

print(f"New proxy token: {new_proxy_token}")
print(f"New admin token: {new_admin_token}")

cmd = (
    f"docker run -d "
    f"--name metapi "
    f"--network=host "
    f"-e ADMIN_TOKEN={new_admin_token} "
    f"-e PROXY_TOKEN={new_proxy_token} "
    f"-e TOKEN_MODE=uniform "
    f"-e PORT=4000 "
    f"1467078763/metapi:latest"
)
client.exec_command(cmd)
print("Started new Metapi container")

time.sleep(5)

# Check status
stdin, stdout, stderr = client.exec_command("docker ps --filter 'name=metapi' --format '{{.Names}}\\t{{.Status}}'")
print("Status:", stdout.read().decode().strip())

# Save tokens to file
with open("C:\\Users\\Administrator\\.openclaw\\workspace\\metapi_tokens.txt", "w") as f:
    f.write(f"Metapi Admin Token: {new_admin_token}\\n")
    f.write(f"Metapi Proxy Token: {new_proxy_token}\\n")
    f.write(f"Dashboard URL: http://38.165.43.138:4000\\n")

print("\\nTokens saved to metapi_tokens.txt")
client.close()
