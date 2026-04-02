import paramiko

host = '38.165.43.138'
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=22, username='root', password='ltboFFNH6410', timeout=15)

# Test gpt-5.4 through Metapi after restart
cmd = 'curl -s --max-time 15 -X POST "http://localhost:4000/v1/chat/completions" -H "Authorization: Bearer new-proxy-token-12345678901234567890" -H "Content-Type: application/json" -d \'{"model":"gpt-5.4","messages":[{"role":"user","content":"say hi"}],"max_tokens":5}\''
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip()
print("Metapi gpt-5.4:", result[:200])

# Test M2.7-highspeed
cmd2 = 'curl -s --max-time 15 -X POST "http://localhost:4000/v1/chat/completions" -H "Authorization: Bearer new-proxy-token-12345678901234567890" -H "Content-Type: application/json" -d \'{"model":"MiniMax-M2.7-highspeed","messages":[{"role":"user","content":"say hi"}],"max_tokens":5}\''
stdin, stdout, stderr = client.exec_command(cmd2)
result2 = stdout.read().decode().strip()
print("Metapi M2.7-highspeed:", result2[:200])

# Test M2.7
cmd3 = 'curl -s --max-time 15 -X POST "http://localhost:4000/v1/chat/completions" -H "Authorization: Bearer new-proxy-token-12345678901234567890" -H "Content-Type: application/json" -d \'{"model":"MiniMax-M2.7","messages":[{"role":"user","content":"say hi"}],"max_tokens":5}\''
stdin, stdout, stderr = client.exec_command(cmd3)
result3 = stdout.read().decode().strip()
print("Metapi M2.7:", result3[:200])

client.close()
