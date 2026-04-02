import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Check container IPs
stdin, stdout, stderr = client.exec_command(
    "docker network inspect one-api_default --format '{{range .Containers}}{{.Name}} {{.IPv4Address}}{{end}}'"
)
print("Network containers:", stdout.read().decode().strip())

# Check one-api container IP
stdin, stdout, stderr = client.exec_command(
    "docker inspect one-api --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'"
)
print("One API IP:", stdout.read().decode().strip())

# Check metapi container IP
stdin, stdout, stderr = client.exec_command(
    "docker inspect metapi --format '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}'"
)
print("Metapi IP:", stdout.read().decode().strip())

client.close()
