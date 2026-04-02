import paramiko
import sys

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

try:
    client.connect(host, port=port, username=username, password=password, timeout=10)
    print("SSH Connected!")
    
    # Check docker
    stdin, stdout, stderr = client.exec_command("docker --version")
    print("Docker:", stdout.read().decode().strip())
    
    # Check existing containers
    stdin, stdout, stderr = client.exec_command("docker ps --format '{{.Names}}\\t{{.Status}}'")
    print("Containers:", stdout.read().decode().strip())
    
    # Check if Metapi is already installed
    stdin, stdout, stderr = client.exec_command("docker ps -a --filter 'name=metapi' --format '{{.Names}}'")
    metapi = stdout.read().decode().strip()
    print("Metapi installed:", "Yes" if metapi else "No")
    
    # Check if port 3001 is in use (Metapi default port)
    stdin, stdout, stderr = client.exec_command("ss -tlnp | grep 3001 || netstat -tlnp | grep 3001 || echo 'port 3001 not in use'")
    print("Port 3001:", stdout.read().decode().strip())
    
    client.close()
except Exception as e:
    print(f"Error: {e}")
