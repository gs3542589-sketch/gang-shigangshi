import paramiko
import sys

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
try:
    client.connect('38.165.43.138', 22, 'root', 'ltboFFNH6410', timeout=10)
    
    # Check Docker containers
    stdin, stdout, stderr = client.exec_command('docker ps --format "table {{.Names}}\t{{.Status}}"')
    print('=== Docker Containers ===')
    print(stdout.read().decode())
    err = stderr.read().decode()
    if err:
        print('STDERR:', err)
    
    # Check Metapi
    stdin, stdout, stderr = client.exec_command('curl -s http://localhost:4000/api/v1/info || echo Metapi not responding')
    print('=== Metapi Status ===')
    print(stdout.read().decode())
    
    # Check port 3000 (One API)
    stdin, stdout, stderr = client.exec_command('docker ps')
    print('=== All Containers ===')
    print(stdout.read().decode())
    
    client.close()
except Exception as e:
    print(f'Error: {e}')
