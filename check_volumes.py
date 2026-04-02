import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check what volumes are mounted in the container
stdin, stdout, stderr = client.exec_command("docker inspect metapi --format '{{json .Mounts}}'")
import json
mounts_raw = stdout.read().decode().strip()
try:
    mounts = json.loads(mounts_raw)
    for m in mounts:
        print(f"Volume: {m}")
except:
    print("Mounts:", mounts_raw)

# Check if there's a named volume
stdin, stdout, stderr = client.exec_command("docker volume ls")
print("\nVolumes:", stdout.read().decode().strip())

# Check the image's entrypoint/default volumes
stdin, stdout, stderr = client.exec_command("docker inspect 1467078763/metapi:latest --format '{{json .Config.Volumes}}'")
print("\nImage volumes:", stdout.read().decode().strip())

# Look for where hub.db might persist
stdin, stdout, stderr = client.exec_command("find /var/lib/docker/volumes -name 'hub.db' 2>/dev/null || echo 'not in volumes'")
print("\nDB in volumes:", stdout.read().decode().strip())

client.close()
