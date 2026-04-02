import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Try the docker hub mirror
print("=== Try docker.io/1467078763/metapi:latest ===")
stdin, stdout, stderr = client.exec_command("docker pull docker.io/1467078763/metapi:latest 2>&1")
channel = stdout.channel
while not channel.exit_status_ready():
    if channel.recv_ready():
        import select
        readable, _, _ = select.select([channel], [], [], 0.5)
        if readable:
            data = channel.recv(1024).decode()
            if data:
                print(data, end='')
print(stdout.read().decode())
print(stderr.read().decode())

# Check images again
stdin, stdout, stderr = client.exec_command("docker images --format '{{.Repository}}:{{.Tag}}' | grep -i metapi")
print("Metapi:", stdout.read().decode().strip() or "not found")

client.close()
