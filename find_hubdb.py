import paramiko

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

# Find the hub.db location
stdin, stdout, stderr = client.exec_command('docker inspect metapi --format "{{range .Mounts}}{{.Source}} {{.Destination}}{{"\\n"}}{{end}}" 2>&1')
print("=== Mounts ===")
print(stdout.read().decode().strip())

# Also check the volume
stdin, stdout, stderr = client.exec_command('docker volume inspect metapi-data --format "{{.Mountpoint}}" 2>&1')
print("\n=== Volume mountpoint ===")
print(stdout.read().decode().strip())

# Try to find the db file on host
stdin, stdout, stderr = client.exec_command('find / -name "hub.db" 2>/dev/null | grep -v proc')
print("\n=== hub.db locations ===")
print(stdout.read().decode().strip())

# Check what tables exist
stdin, stdout, stderr = client.exec_command('docker exec metapi sh -c "apt-get install -y sqlite3 > /dev/null 2>&1; sqlite3 /app/data/hub.db .tables" 2>&1')
print("\n=== Tables ===")
print(stdout.read().decode().strip())

# Get current upstreams config
stdin, stdout, stderr = client.exec_command('docker exec metapi sh -c "sqlite3 /app/data/hub.db \'SELECT * FROM upstream;\'" 2>&1 || docker exec metapi sh -c "sqlite3 /app/data/hub.db .schema" 2>&1 | head -50')
print("\n=== upstream schema/data ===")
print(stdout.read().decode().strip()[:2000])

client.close()
