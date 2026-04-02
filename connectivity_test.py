import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Test connectivity from metapi to one-api
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi curl -s --max-time 5 "
    "'http://172.18.0.2:3000/v1/models' "
    "-H 'Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee' 2>&1 | head -c 200"
)
result = stdout.read().decode().strip()
print("Metapi -> OneAPI (172.18.0.2):", result[:200] if result else "(empty)")

# Also test with container name
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi curl -s --max-time 5 "
    "'http://one-api:3000/v1/models' "
    "-H 'Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee' 2>&1 | head -c 200"
)
result2 = stdout.read().decode().strip()
print("Metapi -> one-api (hostname):", result2[:200] if result2 else "(empty)")

# Check if containers are on the same network
stdin, stdout, stderr = client.exec_command(
    "docker network inspect one-api_default --format '{{range .Containers}}{{.Name}} {{.IPv4Address}}{{end}}'"
)
print("\nContainers on one-api_default:", stdout.read().decode().strip())

client.close()
