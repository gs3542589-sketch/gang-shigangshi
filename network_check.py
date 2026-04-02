import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Test if one-api is reachable from metapi container via 127.0.0.1
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi curl -s --max-time 5 "
    "'http://127.0.0.1:3000/v1/models' "
    "-H 'Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee' 2>&1 | head -c 1000"
)
result = stdout.read().decode().strip() + stderr.read().decode().strip()
print("One API from metapi (127.0.0.1):", result[:500] if result else "(empty)")

# Also test if one-api is reachable from host directly
stdin, stdout, stderr = client.exec_command(
    "curl -s --max-time 5 "
    "'http://127.0.0.1:3000/v1/models' "
    "-H 'Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee' 2>&1 | head -c 1000"
)
result2 = stdout.read().decode().strip() + stderr.read().decode().strip()
print("One API from host:", result2[:500] if result2 else "(empty)")

# Check one-api container network
stdin, stdout, stderr = client.exec_command("docker inspect one-api --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'")
oneapi_ip = stdout.read().decode().strip()
print("One API container IP:", oneapi_ip)

# Check metapi container network
stdin, stdout, stderr = client.exec_command("docker inspect metapi --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'")
metapi_ip = stdout.read().decode().strip()
print("Metapi container IP:", metapi_ip)

# Check what network metapi is on
stdin, stdout, stderr = client.exec_command("docker inspect metapi --format '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}'")
metapi_networks = stdout.read().decode().strip()
print("Metapi networks:", metapi_networks)

# Check one-api network
stdin, stdout, stderr = client.exec_command("docker inspect one-api --format '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}'")
oneapi_networks = stdout.read().decode().strip()
print("One API networks:", oneapi_networks)

client.close()
