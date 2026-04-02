import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check One API port mapping
stdin, stdout, stderr = client.exec_command("docker port one-api")
ports = stdout.read().decode().strip()
print("One API ports:", ports)

# Check one-api base URL inside container
stdin, stdout, stderr = client.exec_command("docker inspect one-api --format '{{range .NetworkSettings.Ports}}{{.}} {{end}}'")
print("One API network ports:", stdout.read().decode().strip())

# Check if port 3000 on host is accessible
stdin, stdout, stderr = client.exec_command("ss -tlnp | grep -E '3000|3001' || netstat -tlnp 2>/dev/null | grep -E '3000|3001'")
print("Ports 3000/3001:", stdout.read().decode().strip())

# Check docker network
stdin, stdout, stderr = client.exec_command("docker network ls")
print("Networks:", stdout.read().decode().strip())

client.close()
