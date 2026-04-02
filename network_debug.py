import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Check full iptables rules
stdin, stdout, stderr = client.exec_command(
    "iptables -L FORWARD -n -v 2>&1 | head -20"
)
print("FORWARD chain:", stdout.read().decode().strip())

# Check DOCKER-ISOLATION
stdin, stdout, stderr = client.exec_command(
    "iptables -L DOCKER-ISOLATION -n -v 2>&1 | head -10"
)
print("DOCKER-ISOLATION:", stdout.read().decode().strip())

# Try ping
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi ping -c 2 172.18.0.2 2>&1 | head -5"
)
print("Ping result:", stdout.read().decode().strip())

# Try with one-api hostname
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi ping -c 2 one-api 2>&1 | head -5"
)
print("Ping by hostname:", stdout.read().decode().strip())

client.close()
