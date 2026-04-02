import paramiko

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'
sk_cp_key = 'sk-cp-TTwMB0-dOU8IBFTaYT6bBN4F7z6ec4G353QxGbTPC4ThwVcZADIT_PZcT2a39MUIaLKe2o-ckxcJQNMFroAWB-O02fFGiU3sm1u8kUpm4xAJgjIduyfzZ4A'

# Check account 2 access_token
stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"SELECT id, site_id, access_token FROM accounts WHERE id=2;\"")
print("Account 2 access_token:", stdout.read().decode().strip())

# Update access_token with the sk-cp- key
update_sql = f"UPDATE accounts SET access_token = '{sk_cp_key}' WHERE id = 2;"
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{update_sql}"')
print("Update result:", stdout.read().decode().strip() or "OK", stderr.read().decode().strip()[:100])

# Verify
stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"SELECT id, site_id, SUBSTR(access_token, 1, 15) FROM accounts WHERE id=2;\"")
print("After update:", stdout.read().decode().strip())

# Check model_availability for account 2
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT model_name, available FROM model_availability WHERE account_id=2;"')
print("\nModel availability for account 2:")
print(stdout.read().decode().strip())

# Check downstream_api_keys
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, name, key, allowed_route_ids, site_weight_multipliers FROM downstream_api_keys;"')
print("\ndownstream_api_keys:")
print(stdout.read().decode().strip())

# Check account_tokens
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT * FROM account_tokens;"')
print("\naccount_tokens:")
print(stdout.read().decode().strip() or "EMPTY")

# How does metapi route? Check settings for router config
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT key FROM settings;"')
print("\nSettings keys:")
print(stdout.read().decode().strip())

client.close()
