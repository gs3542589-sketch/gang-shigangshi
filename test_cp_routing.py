import paramiko

host = '38.165.43.138'
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=22, username='root', password='ltboFFNH6410', timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Test directly on VPS
cmd = 'curl -s --max-time 10 -X POST "http://localhost:4000/v1/chat/completions" -H "Authorization: Bearer new-proxy-token-12345678901234567890" -H "Content-Type: application/json" -d \'{"model":"MiniMax-M2.7","messages":[{"role":"user","content":"hi"}],"max_tokens":5}\''
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip()
print("Direct test result:", result[:300])

# Check accounts.extra_config for account 2
stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"SELECT extra_config FROM accounts WHERE id=2;\"")
print("\nAccount 2 extra_config:", stdout.read().decode().strip()[:200])

# Check default_site_seed_v1 setting
stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"SELECT value FROM settings WHERE key='default_site_seed_v1';\"")
print("\ndefault_site_seed_v1:", stdout.read().decode().strip())

# Try inserting a test account token
stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"INSERT INTO account_tokens (account_id, name, token, source) VALUES (2, 'cp-key', 'sk-cp-test', 'manual');\"")
print("\naccount_tokens insert:", stdout.read().decode().strip() or "OK", stderr.read().decode().strip()[:100])

stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"SELECT * FROM account_tokens WHERE account_id=2;\"")
print("account_tokens for 2:", stdout.read().decode().strip())

# Restart metapi to pick up changes
stdin, stdout, stderr = client.exec_command('docker restart metapi')
print("\nRestart metapi:", stdout.read().decode().strip())

import time; time.sleep(4)

# Test again after restart
stdin, stdout, stderr = client.exec_command(cmd)
print("\nAfter restart test:", stdout.read().decode().strip()[:300])

client.close()
