import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Try docker hub mirror image
print("=== Pulling from Docker Hub mirror ===")
stdin, stdout, stderr = client.exec_command("docker pull docker.io/cita777/metapi:latest 2>&1")
channel = stdout.channel
while not channel.exit_status_ready():
    if channel.recv_ready():
        import select
        readable, _, _ = select.select([channel], [], [], 0.5)
        if readable:
            data = channel.recv(1024).decode()
            if data:
                print(data, end='')

# Check available images
stdin, stdout, stderr = client.exec_command("docker images --format '{{.Repository}}:{{.Tag}}' | grep -i metapi")
metapi_img = stdout.read().decode().strip()
print("Metapi images:", metapi_img or "not found")

# Also check what images are available
stdin, stdout, stderr = client.exec_command("docker images --format '{{.Repository}}:{{.Tag}}'")
print("All images:", stdout.read().decode().strip())

client.close()
