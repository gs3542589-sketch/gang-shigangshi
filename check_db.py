import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check the database for tokens
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi sqlite3 /app/data/hub.db "
    "'SELECT * FROM settings;' 2>&1 || "
    "docker exec metapi sqlite3 /app/data/hub.db "
    "'.tables' 2>&1"
)
print("DB tables:", stdout.read().decode().strip())

# Check if there's a settings table with tokens
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi sqlite3 /app/data/hub.db "
    "'SELECT key, value FROM app_config;' 2>&1"
)
print("App config:", stdout.read().decode().strip())

# Try to find where the token is stored
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi sqlite3 /app/data/hub.db "
    "'SELECT * FROM settings;' 2>&1"
)
print("Settings:", stdout.read().decode().strip())

client.close()
