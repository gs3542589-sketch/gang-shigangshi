import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

print("=== Pulling Metapi image ===")
stdin, stdout, stderr = client.exec_command("docker pull cita777/metapi:latest 2>&1")
# Use recv to get output in real-time
channel = stdout.channel
while not channel.exit_status_ready():
    if channel.recv_ready():
        import select
        readable, _, _ = select.select([channel], [], [], 0.5)
        if readable:
            data = channel.recv(1024).decode()
            if data:
                print(data, end='')

# Get final output
stdout_data = stdout.read().decode()
stderr_data = stderr.read().decode()
print("STDOUT:", stdout_data)
if stderr_data:
    print("STDERR:", stderr_data)

# Check if pull succeeded
stdin, stdout, stderr = client.exec_command("docker images cita777/metapi --format '{{.Repository}}:{{.Tag}}'")
img = stdout.read().decode().strip()
print("Image:", img or "NOT FOUND")

client.close()
