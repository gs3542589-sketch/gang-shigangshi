import paramiko
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect('38.165.43.138', 22, 'root', 'ltboFFNH6410', timeout=10)
stdin, stdout, stderr = ssh.exec_command('docker ps --format "{{.Names}} {{.Status}}" 2>&1')
print(stdout.read().decode())
ssh.close()
