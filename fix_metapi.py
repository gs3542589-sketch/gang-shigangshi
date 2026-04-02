import paramiko
import json

host = '38.165.43.138'
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(hostname=host, port=22, username='root', password='ltboFFNH6410', timeout=15)

# Restart Metapi
stdin, stdout, stderr = client.exec_command('docker restart metapi')
print("Restart metapi:", stdout.read().decode().strip())

import time; time.sleep(5)

# Test sk-cp- key directly via MiniMax API
cmd = 'curl -s --max-time 10 -X POST "https://api.minimax.io/v1/chat/completions" -H "Authorization: Bearer sk-cp-TTwMB0-dOU8IBFTaYT6bBN4F7z6ec4G353QxGbTPC4ThwVcZADIT_PZcT2a39MUIaLKe2o-ckxcJQNMFroAWB-O02fFGiU3sm1u8kUpm4xAJgjIduyfzZ4A" -H "Content-Type: application/json" -d \'{"model":"MiniMax-M2.7","messages":[{"role":"user","content":"say hi"}],"max_tokens":5}\''
stdin, stdout, stderr = client.exec_command(cmd)
result = stdout.read().decode().strip()
print("\n=== sk-cp- direct test ===")
print(result[:300])

# Test via Metapi after restart
cmd2 = 'curl -s --max-time 10 -X POST "http://localhost:4000/v1/chat/completions" -H "Authorization: Bearer new-proxy-token-12345678901234567890" -H "Content-Type: application/json" -d \'{"model":"MiniMax-M2.7","messages":[{"role":"user","content":"hi"}],"max_tokens":5}\''
stdin, stdout, stderr = client.exec_command(cmd2)
result2 = stdout.read().decode().strip()
print("\n=== Metapi after restart ===")
print(result2[:300])

# Check Metapi logs for latest errors
stdin, stdout, stderr = client.exec_command('docker logs metapi --tail 30 2>&1')
print("\n=== Metapi latest logs ===")
print(stdout.read().decode().strip()[-1000:])

client.close()
