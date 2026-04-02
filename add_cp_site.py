import paramiko

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Get full sites data (all columns)
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT * FROM sites WHERE id=8;"')
print("=== Site 8 (海翠鸟) ===")
print(stdout.read().decode().strip())

# Check token_routes full schema
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} ".schema token_routes"')
print("\n=== token_routes schema ===")
print(stdout.read().decode().strip())

# Get token_routes with all columns
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT * FROM token_routes;"')
print("\n=== All token_routes ===")
print(stdout.read().decode().strip())

# Check accounts table fully
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, site_id, username, balance, status FROM accounts;"')
print("\n=== accounts ===")
print(stdout.read().decode().strip())

# Try inserting a new site for sk-cp-
sk_cp_key = 'sk-cp-TTwMB0-dOU8IBFTaYT6bBN4F7z6ec4G353QxGbTPC4ThwVcZADIT_PZcT2a39MUIaLKe2o-ckxcJQNMFroAWB-O02fFGiU3sm1u8kUpm4xAJgjIduyfzZ4A'

insert_sql = f"""INSERT INTO sites (site_name, name, url, platform, status, api_key, is_pinned, sort_order)
VALUES ('MiniMax-Portal-CP', 'MiniMax官方-CP低速版', 'https://api.minimax.io', 'openai', 'active', '{sk_cp_key}', 0, 0);"""

stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{insert_sql}"')
print("\n=== Insert site result ===")
print("STDOUT:", stdout.read().decode().strip())
print("STDERR:", stderr.read().decode().strip())

# Verify insertion
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, name, url, platform, status FROM sites WHERE id >= 8;"')
print("\n=== Sites after insert ===")
print(stdout.read().decode().strip())

client.close()
