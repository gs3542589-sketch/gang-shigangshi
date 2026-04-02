import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Check logs after the proxy request
stdin, stdout, stderr = client.exec_command("docker logs metapi --since 30s 2>&1")
logs = stdout.read().decode().strip()
print("Recent logs:")
for line in logs.split('\n'):
    print(' ', line)

# Check if the request got a response
stdin, stdout, stderr = client.exec_command(
    "curl -s --max-time 5 'http://172.18.0.2:3000/v1/chat/completions' "
    "-H 'Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee' "
    "-H 'Content-Type: application/json' "
    "-d '{\"model\":\"gpt-5.4\",\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}],\"max_tokens\":5}' 2>&1"
)
result = stdout.read().decode().strip()
print("\nDirect One API:", result[:200])

client.close()
