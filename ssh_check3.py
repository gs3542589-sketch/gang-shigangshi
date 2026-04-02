import paramiko
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect('38.165.43.138', 22, 'root', 'ltboFFNH6410', timeout=10)

# Check metapi sites and accounts
stdin, stdout, stderr = ssh.exec_command('docker exec metapi sh -c "sqlite3 /data/hub.db \\"SELECT COUNT(*) FROM sites; SELECT COUNT(*) FROM accounts; SELECT COUNT(*) FROM model_availability; SELECT name FROM sites;\\"" 2>&1')
print("Metapi DB status:")
print(stdout.read().decode())
print(stderr.read().decode())

ssh.close()
