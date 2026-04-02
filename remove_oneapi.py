import paramiko
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect('38.165.43.138', 22, 'root', 'ltboFFNH6410', timeout=10)

# Stop and remove One API container
stdin, stdout, stderr = client.exec_command('docker stop one-api && docker rm one-api && echo One API removed')
print(stdout.read().decode())
print(stderr.read().decode())

# Check if any container on port 3000
stdin, stdout, stderr = client.exec_command('docker ps --format "{{.Names}} {{.Ports}}" | grep 3000 || echo No container on port 3000')
print(stdout.read().decode())

client.close()
