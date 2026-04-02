import paramiko

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Check account_tokens schema
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} ".schema account_tokens"')
print("=== account_tokens schema ===")
print(stdout.read().decode().strip())

# Check current account_tokens
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, site_id, name, access_token, status FROM account_tokens LIMIT 10;"')
print("\n=== account_tokens ===")
print(stdout.read().decode().strip())

# Check downstream_api_keys
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} ".schema downstream_api_keys"')
print("\n=== downstream_api_keys schema ===")
print(stdout.read().decode().strip())

# Check current downstream keys
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, key_masked, status FROM downstream_api_keys LIMIT 5;"')
print("\n=== downstream_api_keys ===")
print(stdout.read().decode().strip())

client.close()
