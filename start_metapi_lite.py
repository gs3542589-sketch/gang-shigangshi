import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"
new_proxy_token = "YvKNiwC7Ey5PDEZdKSxH0_WnyRrzbE1dwJL9T0_u4Go"
new_admin_token = "EUYjbqByO2lLVFVRTrt2Uf8tDb2GnpzLg9yPQj9h0Zs"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Remove old container
client.exec_command("docker rm -f metapi 2>/dev/null")
time.sleep(1)

# Get One API container IP
stdin, stdout, stderr = client.exec_command(
    "docker inspect one-api --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'"
)
oneapi_ip = stdout.read().decode().strip()
print(f"One API IP: {oneapi_ip}")

# Start Metapi with memory limit, connected to one-api network
# Use --rm for auto-cleanup on exit, limit memory to 512MB
cmd = (
    "docker run -d "
    "--name metapi "
    "--network=one-api_default "
    "-p 4000:4000 "
    "-m 512m "
    f"-e ADMIN_TOKEN={new_admin_token} "
    f"-e PROXY_TOKEN={new_proxy_token} "
    "-e TOKEN_MODE=uniform "
    "-e PORT=4000 "
    "-e UPSTREAM_ONE_API_URL=http://{}:3000 "
    f"-e UPSTREAM_ONE_API_TOKEN={new_proxy_token} "
    "1467078763/metapi:latest".format(oneapi_ip)
)
print(f"Starting Metapi with cmd:\n{cmd}")
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip()
print(f"Container ID: {result}")

time.sleep(8)

# Check if running
stdin, stdout, stderr = client.exec_command("docker ps --filter 'name=metapi' --format '{{.Names}}\\t{{.Status}}'")
status = stdout.read().decode().strip()
print(f"Status: {status}")

# Check logs
stdin, stdout, stderr = client.exec_command("docker logs metapi --tail 10 2>&1")
logs = stdout.read().decode().strip()
print(f"Logs: {logs}")

client.close()
