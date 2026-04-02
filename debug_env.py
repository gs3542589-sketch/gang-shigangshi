import paramiko
import time

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check what env vars are set inside the container
stdin, stdout, stderr = client.exec_command("docker exec metapi env | grep -E 'ADMIN|PROXY|TOKEN' 2>&1")
print("Env vars in container:")
print(stdout.read().decode().strip())

# Check if old data directory is persisting tokens
stdin, stdout, stderr = client.exec_command("ls -la /root/metapi-data/ 2>/dev/null || ls -la /data/ 2>/dev/null || echo 'no data dir'")
print("\nData dirs:", stdout.read().decode().strip())

# Try to find where the DB is
stdin, stdout, stderr = client.exec_command("docker exec metapi sh -c 'ls /app/*.db /data/*.db /app/data/*.db 2>/dev/null || echo no-db-found'")
print("\nDB files:", stdout.read().decode().strip())

# Check docker logs for startup env processing
stdin, stdout, stderr = client.exec_command("docker logs metapi --tail 5 2>&1")
print("\nStartup logs:", stdout.read().decode().strip())

client.close()
