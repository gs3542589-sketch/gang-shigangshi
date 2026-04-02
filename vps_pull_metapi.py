import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check if host network mode is supported
stdin, stdout, stderr = client.exec_command("docker info --format '{{.DefaultNetworkBridge}}'")
print("Default bridge:", stdout.read().decode().strip())

# Check kernel version for host network support
stdin, stdout, stderr = client.exec_command("uname -r")
print("Kernel:", stdout.read().decode().strip())

# Try to pull metapi image
print("\n=== Pulling Metapi image ===")
stdin, stdout, stderr = client.exec_command("docker pull Cita777/metapi:latest 2>&1")
for line in stdout:
    print(line.strip())
for line in stderr:
    print(line.strip())

client.close()
