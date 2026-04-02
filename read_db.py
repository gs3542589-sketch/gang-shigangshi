import paramiko

host = "38.165.43.138"
port = 22
username = "root"
password = "ltboFFNH6410"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=username, password=password, timeout=10)

# Check .env file in container
stdin, stdout, stderr = client.exec_command("docker exec metapi cat /app/.env 2>/dev/null || echo 'no .env'")
print(".env content:", stdout.read().decode().strip())

# Check the actual settings in the database via Python
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi python3 -c "
    "\"import sqlite3; conn = sqlite3.connect('/app/data/hub.db'); "
    "cursor = conn.cursor(); "
    "cursor.execute('SELECT name FROM sqlite_master WHERE type=\\'table\\''); "
    "print([r[0] for r in cursor.fetchall()])\" 2>&1"
)
tables = stdout.read().decode().strip()
print("\nDB tables:", tables)

# Try to read the admin_token from the DB
stdin, stdout, stderr = client.exec_command(
    "docker exec metapi python3 -c "
    "\"import sqlite3; conn = sqlite3.connect('/app/data/hub.db'); "
    "cursor = conn.cursor(); "
    "try: cursor.execute('SELECT * FROM settings'); "
    "print(cursor.fetchall()) "
    "except: pass; "
    "try: cursor.execute('SELECT * FROM app_config'); "
    "print(cursor.fetchall()) "
    "except: pass\" 2>&1"
)
print("DB content:", stdout.read().decode().strip())

client.close()
