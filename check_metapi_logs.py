import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check Metapi logs
stdin, stdout, stderr = client.exec_command("docker logs metapi --tail 30 2>&1")
logs = stdout.read().decode() + stderr.read().decode()
print("Metapi logs:")
print(logs)

client.close()
