import paramiko

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Check accounts schema fully
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} ".schema accounts"')
print("=== accounts schema ===")
print(stdout.read().decode().strip())

# Check existing account 1
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT * FROM accounts WHERE id=1;" | base64')
print("\n=== Account 1 (base64) ===")
print(stdout.read().decode().strip())

client.close()
