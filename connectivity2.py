import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Try different connectivity tests
tests = [
    "docker exec metapi wget -q -O- --timeout=5 http://172.18.0.2:3000/ 2>&1 | head -c 100",
    "docker exec metapi sh -c 'exec 3<>/dev/tcp/172.18.0.2/3000 && echo connected' 2>&1",
    "docker exec one-api wget -q -O- --timeout=5 http://localhost:3000/ 2>&1 | head -c 100",
]

for t in tests:
    stdin, stdout, stderr = client.exec_command(t)
    result = stdout.read().decode().strip() + stderr.read().decode().strip()
    print(f"Test: {t[:60]}...")
    print(f"  Result: {result[:100]}")
    print()

# Check if there's a timeout issue with the curl to One API
stdin, stdout, stderr = client.exec_command(
    "timeout 5 docker exec metapi wget -q -O- http://172.18.0.2:3000/v1/models 2>&1 | head -c 200"
)
result = stdout.read().decode().strip() + stderr.read().decode().strip()
print("Quick test:", result[:200])

client.close()
