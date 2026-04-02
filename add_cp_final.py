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
sk_cp_key = 'sk-cp-TTwMB0-dOU8IBFTaYT6bBN4F7z6ec4G353QxGbTPC4ThwVcZADIT_PZcT2a39MUIaLKe2o-ckxcJQNMFroAWB-O02fFGiU3sm1u8kUpm4xAJgjIduyfzZ4A'

# Create account for site 9 with the API key
extra_config = '{"credentialMode":"apikey","runtimeHealth":{"state":"healthy","reason":"Initial setup","source":"manual","checkedAt":"2026-04-01T10:00:00.000Z"}}'
insert_account = f"INSERT INTO accounts (site_id, username, access_token, balance, status, extra_config) VALUES (9, 'minimax-api-cp', '{sk_cp_key}', 0, 'active', '{extra_config}');"

stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{insert_account}"')
print("Insert account:", stdout.read().decode().strip() or "OK", stderr.read().decode().strip()[:100])

# Get new account ID
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id FROM accounts WHERE site_id=9;"')
new_account_id = stdout.read().decode().strip()
print(f"New account ID: {new_account_id}")

if new_account_id:
    # Add model availability
    models = ['MiniMax-M2.7', 'MiniMax-M2.5', 'MiniMax-M2.7-highspeed', 'MiniMax-M2.5-highspeed', 'MiniMax-M2', 'MiniMax-M2.1', 'MiniMax-M2.1-highspeed']
    for model in models:
        ins = f"INSERT INTO model_availability (account_id, model_name, available, is_manual) VALUES ({new_account_id}, '{model}', 1, 1);"
        stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{ins}"')
        err = stderr.read().decode().strip()
        if err: print(f"ERR {model}: {err[:80]}")
    print("Model availability done")

    # Update health JSON
    stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"SELECT value FROM settings WHERE key='token_router_site_runtime_health_v1';\"")
    health_raw = stdout.read().decode().strip()
    health = json.loads(health_raw)

    template = {
        'penaltyScore': 0, 'latencyEmaMs': 7000, 'transientFailureStreak': 0,
        'lastTransientFailureAtMs': None, 'breakerLevel': 0, 'breakerUntilMs': None,
        'lastUpdatedAtMs': 1775037600000, 'lastFailureAtMs': None, 'lastSuccessAtMs': None
    }
    health['globalBySiteId'][new_account_id] = template.copy()
    health['modelBySiteId'][new_account_id] = {}
    for model in models:
        health['modelBySiteId'][new_account_id][model.lower()] = template.copy()

    new_health = json.dumps(health).replace("'", "''")
    update_sql = f"UPDATE settings SET value = '{new_health}' WHERE key = 'token_router_site_runtime_health_v1';"
    stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{update_sql}"')
    print("Health update:", stdout.read().decode().strip() or "OK")

    # Restart metapi
    stdin, stdout, stderr = client.exec_command('docker restart metapi')
    print("Restart metapi:", stdout.read().decode().strip())

    # Verify
    import time; time.sleep(3)
    stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, site_id, username FROM accounts WHERE id={new_account_id};"')
    print("\nAccount:", stdout.read().decode().strip())
    stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT COUNT(*) FROM model_availability WHERE account_id={new_account_id};"')
    print("Model count:", stdout.read().decode().strip())
    stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, name, url FROM sites WHERE id=9;"')
    print("Site 9:", stdout.read().decode().strip())

client.close()
print("\nALL DONE")
