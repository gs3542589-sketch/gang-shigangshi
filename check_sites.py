import paramiko
import json

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Check current sites
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, name, url, platform, status, api_key FROM sites;"')
print("=== Current Sites ===")
print(stdout.read().decode().strip())

# Check token_routes
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, model_pattern, enabled FROM token_routes;"')
print("\n=== Token Routes ===")
print(stdout.read().decode().strip())

# Check model_availability
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, model_name, available FROM model_availability LIMIT 10;"')
print("\n=== Model Availability ===")
print(stdout.read().decode().strip())

# Check settings
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT * FROM settings;"')
print("\n=== Settings ===")
print(stdout.read().decode().strip())

# Check token_model_availability
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} ".schema token_model_availability"')
print("\n=== token_model_availability schema ===")
print(stdout.read().decode().strip())

client.close()
