import paramiko

host = '38.165.43.138'
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=22, username='root', password='ltboFFNH6410', timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Check what channel 1 is (公益站)
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, name, endpoint, status FROM channels LIMIT 10;"')
print("=== One API channels ===")
print(stdout.read().decode().strip())

# Check One API model status
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, name, status FROM models LIMIT 10;"')
print("\n=== One API models ===")
print(stdout.read().decode().strip())

# Check One API tokens/keys
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, key, used_quota, remain_quota FROM tokens LIMIT 5;"')
print("\n=== One API tokens ===")
print(stdout.read().decode().strip())

client.close()
