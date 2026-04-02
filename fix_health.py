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

# Fix extra_config for account 2
extra_config = '{"credentialMode":"apikey","runtimeHealth":{"state":"healthy","reason":"Initial setup","source":"manual","checkedAt":"2026-04-01T10:00:00.000Z"}}'
# Need to escape single quotes in JSON for SQLite
extra_config_escaped = extra_config.replace("'", "''")
stdin, stdout, stderr = client.exec_command(f"sqlite3 {db_path} \"UPDATE accounts SET extra_config = '{extra_config_escaped}' WHERE id = 2;\"")
print("Fix extra_config:", stdout.read().decode().strip() or "OK", stderr.read().decode().strip()[:100] if stderr.read().decode().strip() else "")

# Read and fix health JSON
# Get the health value
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT value FROM settings WHERE key=\'token_router_site_runtime_health_v1\';"')
health_raw = stdout.read().decode().strip()
print(f"Health raw (first 100 chars): {health_raw[:100]}")

# The health JSON might have been corrupted by the previous failed update
# Let's check what it looks like now
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT LENGTH(value) FROM settings WHERE key=\'token_router_site_runtime_health_v1\';"')
print(f"Health length: {stdout.read().decode().strip()}")

# Try to parse it
try:
    health = json.loads(health_raw)
    print("Health JSON is valid")
except:
    print("Health JSON is CORRUPTED, rebuilding from scratch")
    # Rebuild health from scratch based on known state
    health = {
        "version": 1,
        "savedAtMs": 1775037600000,
        "globalBySiteId": {
            "2": {
                "penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0,
                "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None,
                "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None
            },
            "8": {
                "penaltyScore": 0, "latencyEmaMs": 7224, "transientFailureStreak": 0,
                "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None,
                "lastUpdatedAtMs": 1775026894943, "lastFailureAtMs": None, "lastSuccessAtMs": 1775026894943
            }
        },
        "modelBySiteId": {
            "2": {
                "minimax-m2.7": {"penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None},
                "minimax-m2.5": {"penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None},
                "minimax-m2.7-highspeed": {"penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None},
                "minimax-m2.5-highspeed": {"penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None},
                "minimax-m2": {"penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None},
                "minimax-m2.1": {"penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None},
                "minimax-m2.1-highspeed": {"penaltyScore": 0, "latencyEmaMs": 7000, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775037600000, "lastFailureAtMs": None, "lastSuccessAtMs": None}
            },
            "8": {
                "minimax-m2.7-highspeed": {"penaltyScore": 0, "latencyEmaMs": 7224, "transientFailureStreak": 0, "lastTransientFailureAtMs": None, "breakerLevel": 0, "breakerUntilMs": None, "lastUpdatedAtMs": 1775026894943, "lastFailureAtMs": None, "lastSuccessAtMs": 1775026894943}
            }
        }
    }

new_health = json.dumps(health).replace("'", "''")
update_sql = f"UPDATE settings SET value = '{new_health}' WHERE key = 'token_router_site_runtime_health_v1';"
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "{update_sql}"')
print("Health update:", stdout.read().decode().strip() or "OK", stderr.read().decode().strip()[:100] if stderr.read().decode().strip() else "")

# Restart metapi
stdin, stdout, stderr = client.exec_command('docker restart metapi')
print("Restart metapi:", stdout.read().decode().strip())

import time; time.sleep(4)

# Verify
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT id, site_id, username, SUBSTR(access_token, 1, 10) FROM accounts WHERE id=2;"')
print("\nAccount 2:", stdout.read().decode().strip())
stdin, stdout, stderr = client.exec_command(f'sqlite3 {db_path} "SELECT COUNT(*) FROM model_availability WHERE account_id=2;"')
print("Model count for account 2:", stdout.read().decode().strip())

# Test the sk-cp- key via Metapi
stdin, stdout, stderr = client.exec_command('curl -s --max-time 10 -X POST "http://localhost:4000/v1/chat/completions" -H "Authorization: Bearer new-proxy-token-12345678901234567890" -H "Content-Type: application/json" -d "{\\"model\\":\\"MiniMax-M2.7\\",\\"messages\\":[{\\"role\\":\\"user\\",\\"content\\":\\"hi\\"}],\\"max_tokens\\":5}" 2>&1')
print("\nMetapi test (MiniMax-M2.7):", stdout.read().decode().strip()[:200])

client.close()
print("\nDONE")
