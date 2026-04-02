import paramiko
import json

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

# Test connection
stdin, stdout, stderr = client.exec_command('hostname && docker ps --format "{{.Names}}"')
print("HOSTNAME:", stdout.read().decode().strip())
print("DOCKER PS:", stderr.read().decode().strip() or "OK")

# Check Metapi config
stdin, stdout, stderr = client.exec_command('docker exec metapi cat /app/config.json 2>/dev/null || docker exec metapi env | grep METAPI')
print("METAPI ENV:", stdout.read().decode().strip() or "no env vars")
print("METAPI ERR:", stderr.read().decode().strip())

# Check Metapi management API endpoints
stdin, stdout, stderr = client.exec_command('curl -s http://localhost:4000/api/status 2>&1')
print("METAPI /api/status:", stdout.read().decode().strip())

# Check how to add upstream via config file
stdin, stdout, stderr = client.exec_command('ls /opt/metapi/ 2>/dev/null; ls /root/.metapi/ 2>/dev/null; docker exec metapi ls /app/ 2>&1')
print("METAPI FS:", stdout.read().decode().strip())
print("METAPI FS ERR:", stderr.read().decode().strip())

client.close()
print("DONE")
