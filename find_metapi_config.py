import paramiko

host = '38.165.43.138'
port = 22
username = 'root'
password = 'ltboFFNH6410'

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=port, username=username, password=password, timeout=15)

# Find the metapi config file
stdin, stdout, stderr = client.exec_command('docker exec metapi find / -name "*.json" -not -path "*/node_modules/*" 2>/dev/null | grep -v node_modules')
print("=== JSON files in metapi ===")
print(stdout.read().decode().strip())

# Check environment variables
stdin, stdout, stderr = client.exec_command('docker exec metapi env | grep -i "metapi\|config\|token\|key\|secret"')
print("\n=== Metapi env vars ===")
print(stdout.read().decode().strip())

# Check package.json for CLI info
stdin, stdout, stderr = client.exec_command('docker exec metapi cat /app/package.json 2>&1')
print("\n=== package.json ===")
print(stdout.read().decode().strip()[:2000])

# Try the metapi CLI
stdin, stdout, stderr = client.exec_command('docker exec metapi metapi --help 2>&1 || docker exec metapi node /app/dist/index.js --help 2>&1')
print("\n=== metapi CLI help ===")
print(stdout.read().decode().strip()[:2000])
print("ERR:", stderr.read().decode().strip()[:500])

client.close()
