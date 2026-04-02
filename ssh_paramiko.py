import paramiko
import sys

host = '38.165.43.138'
port = 22
username = 'root'
password = 'gqgzDMFM0962'

try:
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    print(f"Connecting to {host}...")
    client.connect(host, port=port, username=username, password=password, timeout=10)
    print("Connected! Running command...")
    stdin, stdout, stderr = client.exec_command("echo SSH_SUCCESS && docker exec one-api ls /app")
    print("STDOUT:", stdout.read().decode())
    print("STDERR:", stderr.read().decode())
    client.close()
    print("Done!")
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    sys.exit(1)
