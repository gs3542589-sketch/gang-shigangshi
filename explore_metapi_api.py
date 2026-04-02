import paramiko
import json

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

admin_token = 'change-me-admin-token'

# Try various API endpoints to find the right one for adding upstreams
endpoints = [
    '/api/upstreams',
    '/api/upstream/list',
    '/api/v1/upstreams',
    '/api/source/list',
    '/api/sources',
    '/api/channel/list',
    '/api/keys',
]

for ep in endpoints:
    stdin, stdout, stderr = client.exec_command(f'curl -s "http://localhost:4000{ep}" -H "Authorization: Bearer {admin_token}" 2>&1')
    result = stdout.read().decode().strip()[:200]
    print(f"{ep}: {result}")

# Check the database type
stdin, stdout, stderr = client.exec_command('docker exec metapi ls /app/dist/server/db/ 2>&1')
print("\n=== DB files ===")
print(stdout.read().decode().strip())

# Check if there's a SQLite file
stdin, stdout, stderr = client.exec_command('find /opt/metapi/ -name "*.db" -o -name "*.sqlite" 2>/dev/null; docker exec metapi sh -c "ls /app/data/" 2>/dev/null')
print("\n=== DB locations ===")
print(stdout.read().decode().strip() or "not found via docker")

# Check how upstreams are configured
stdin, stdout, stderr = client.exec_command('curl -s "http://localhost:4000/api/upstreams" -X POST -H "Authorization: Bearer change-me-admin-token" -H "Content-Type: application/json" -d \'{"name":"test"}\' 2>&1')
print("\n=== POST /api/upstreams ===")
print(stdout.read().decode().strip()[:300])

# Check if there's a web UI API
stdin, stdout, stderr = client.exec_command('docker exec metapi cat /app/dist/server/db/generated/schemaContract.json 2>/dev/null | python3 -c "import sys,json; d=json.load(sys.stdin); print(json.dumps(list(d.keys())[:20], indent=2))" 2>&1')
print("\n=== schemaContract keys ===")
print(stdout.read().decode().strip()[:1000])

client.close()
