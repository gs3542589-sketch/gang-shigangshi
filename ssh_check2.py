import paramiko
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect('38.165.43.138', 22, 'root', 'ltboFFNH6410', timeout=10)
stdin, stdout, stderr = ssh.exec_command('docker ps --format "{{.Names}} {{.Ports}}" 2>&1; echo ---; ss -tlnp | grep 3000 2>&1; echo ---; curl -s http://38.165.43.138:3000/ 2>&1 | head -5')
print(stdout.read().decode())
ssh.close()
