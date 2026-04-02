import paramiko

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Install sqlite3 if not present
stdin, stdout, stderr = client.exec_command('which sqlite3 || apt-get install -y sqlite3 2>&1 | tail -5')
print("=== Install sqlite3 ===")
print(stdout.read().decode().strip())
print("ERR:", stderr.read().decode().strip()[:200])

# List tables
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} ".tables"')
print("\n=== Tables ===")
print(stdout.read().decode().strip())

# Get schema
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} ".schema" | head -80')
print("\n=== Schema ===")
print(stdout.read().decode().strip())

client.close()
