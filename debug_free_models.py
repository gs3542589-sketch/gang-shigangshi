import paramiko
import json

host = '38.165.43.138'
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=22, username='root', password='ltboFFNH6410', timeout=15)

db_path = '/var/lib/docker/volumes/metapi-data/_data/hub.db'

# Check One API status
stdin, stdout, stderr = client.exec_command('docker ps -a --format "{{.Names}}:{{.Status}}"')
print("=== Docker status ===")
print(stdout.read().decode().strip())

# Test One API locally
cmd = 'curl -s --max-time 5 -X POST "http://localhost:3000/v1/chat/completions" -H "Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee" -H "Content-Type: application/json" -d \'{"model":"gpt-5.4","messages":[{"role":"user","content":"hi"}],"max_tokens":3}\''
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip()
print("\n=== One API local test ===")
print(result[:300])

# Check One API logs
stdin, stdout, stderr = client.exec_command('docker logs one-api --tail 20 2>&1')
print("\n=== One API logs ===")
print(stdout.read().decode().strip()[-500:])

# Check Metapi logs
stdin, stdout, stderr = client.exec_command('docker logs metapi --tail 20 2>&1')
print("\n=== Metapi logs ===")
print(stdout.read().decode().strip()[-500:])

# Check One API channels
stdin, stdout, stderr = client.exec_command('curl -s --max-time 5 "http://localhost:3000/api/status" -H "Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee" 2>&1')
print("\n=== One API /api/status ===")
print(stdout.read().decode().strip()[:300])

# Check One API channel 1 (the 公益站 upstream)
stdin, stdout, stderr = client.exec_command('docker exec one-api ls /app/ 2>&1')
print("\n=== One API app dir ===")
print(stdout.read().decode().strip())

client.close()
