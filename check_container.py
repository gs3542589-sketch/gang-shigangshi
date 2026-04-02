import paramiko
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Check memory and network config
stdin, stdout, stderr = client.exec_command('docker inspect metapi --format "mem=%{HostConfig.Memory} network=%{HostConfig.NetworkMode}"')
print("Config:", stdout.read().decode().strip())

# Check memory usage
stdin, stdout, stderr = client.exec_command('docker stats metapi --no-stream --format "%{MemUsage}"')
print("Memory:", stdout.read().decode().strip())

# Check if hub.db exists and when it was last modified
stdin, stdout, stderr = client.exec_command('docker exec metapi ls -la /app/data/')
print("Data dir:", stdout.read().decode().strip())

client.close()
