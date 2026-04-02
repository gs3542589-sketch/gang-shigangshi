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

# Insert new site for MiniMax api.minimax.io with CP key
insert_sql = f"""INSERT INTO sites (name, url, platform, status, api_key, is_pinned, sort_order, global_weight)
VALUES ('MiniMax-API-CP', 'https://api.minimax.io', 'openai', 'active', '{sk_cp_key}', 0, 0, 1.0);"""

stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{insert_sql}"')
print("Insert result:", stdout.read().decode().strip())
print("Insert err:", stderr.read().decode().strip() or "none")

# Check if there's already a site with this URL
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, name, url, platform, status FROM sites;"')
print("\n=== All sites now ===")
output = stdout.read().decode().strip()
for line in output.split('\n'):
    print(line)

# Get the new site ID
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT last_insert_rowid();"')
new_id = stdout.read().decode().strip()
print(f"\nNew site ID: {new_id}")

# Now update model_availability to include models for this new site
# The new site should support MiniMax-M2.7 and M2.5 models
for model in ['MiniMax-M2.7', 'MiniMax-M2.5', 'MiniMax-M2.7-highspeed', 'MiniMax-M2.5-highspeed', 'MiniMax-M2', 'MiniMax-M2.1', 'MiniMax-M2.1-highspeed']:
    upsert = f"""INSERT INTO model_availability (account_id, model_name, available, is_manual)
VALUES ({new_id}, '{model}', 1, 1)
ON CONFLICT(account_id, model_name) DO UPDATE SET available=1, is_manual=1;"""
    stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{upsert}"')
    print(f"Model {model}:", stdout.read().decode().strip() or "OK", stderr.read().decode().strip()[:50] if stderr.read().decode().strip() else "")

# Verify model_availability
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT account_id, model_name, available FROM model_availability WHERE account_id={new_id};"')
print(f"\n=== Model availability for new site {new_id} ===")
print(stdout.read().decode().strip())

# Update the token_router_site_runtime_health to include the new site
# First get current health JSON
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT value FROM settings WHERE key=\'token_router_site_runtime_health_v1\';"')
health_json = stdout.read().decode().strip()
print(f"\n=== Current health JSON (truncated) ===")
print(health_json[:500] if health_json else "EMPTY")

client.close()
print("\nDONE")
