import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check firewall status
stdin, stdout, stderr = client.exec_command("ufw status 2>/dev/null || iptables -L -n 2>/dev/null | head -20")
print("Firewall:", stdout.read().decode().strip())

# Open port 4000
print("\n=== Open port 4000 ===")
stdin, stdout, stderr = client.exec_command("ufw allow 4000/tcp 2>/dev/null && echo 'ufw ok' || (iptables -I INPUT -p tcp --dport 4000 -j ACCEPT && echo 'iptables ok')")
print(stdout.read().decode().strip())

# Verify port is open
stdin, stdout, stderr = client.exec_command("ss -tlnp | grep 4000")
print("Port 4000:", stdout.read().decode().strip())

client.close()
