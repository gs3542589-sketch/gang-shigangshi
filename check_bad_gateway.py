import paramiko

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect("38.165.43.138", port=22, username="root", password="ltboFFNH6410", timeout=10)

# Check container status
stdin, stdout, stderr = client.exec_command("docker ps -a --filter 'name=metapi' --format '{{.Names}}\\t{{.Status}}\\t{{.Ports}}'")
print("Container:", stdout.read().decode().strip())

# Check logs
stdin, stdout, stderr = client.exec_command("docker logs metapi --tail 20 2>&1")
print("Logs:", stdout.read().decode().strip())

client.close()
