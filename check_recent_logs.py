import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Tail the logs
stdin, stdout, stderr = client.exec_command("docker logs metapi --since 1m 2>&1")
logs = stdout.read().decode() + stderr.read().decode()
print("Recent logs:")
print(logs)

client.close()
