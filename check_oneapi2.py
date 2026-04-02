import paramiko

host = '38.165.43.138'
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=22, username='root', password='ltboFFNH6410', timeout=15)

# Check One API channel table via docker
stdin, stdout, stderr = client.exec_command('docker exec one-api sh -c "sqlite3 /data/one-api.db \'.tables\'" 2>&1')
print("=== One API tables ===")
print(stdout.read().decode().strip())

# Get channel info
stdin, stdout, stderr = client.exec_command('docker exec one-api sh -c "sqlite3 /data/one-api.db \'SELECT id, name, base_url, status FROM channels;\'" 2>&1')
print("\n=== Channels ===")
print(stdout.read().decode().strip())

# Get token info (quota status)
stdin, stdout, stderr = client.exec_command('docker exec one-api sh -c "sqlite3 /data/one-api.db \'SELECT id, key, used_quota, remain_quota, unlimited_quota FROM tokens;\'" 2>&1')
print("\n=== Tokens ===")
print(stdout.read().decode().strip())

client.close()
