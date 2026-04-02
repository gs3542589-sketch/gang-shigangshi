import sqlite3
conn = sqlite3.connect('C:/tmp/hub.db')
cursor = conn.cursor()

# Check tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print('=== Tables ===')
for t in tables:
    print(t[0])

# Check sites (upstream providers)
print('\n=== Sites ===')
cursor.execute('SELECT id, name, url, platform FROM sites')
for row in cursor.fetchall():
    print(f'ID: {row[0]}, Name: {row[1]}, URL: {row[2]}, Platform: {row[3]}')

# Check accounts
print('\n=== Accounts ===')
cursor.execute('SELECT id, site_id, access_token FROM accounts')
for row in cursor.fetchall():
    if row[2]:
        print(f'ID: {row[0]}, SiteID: {row[1]}, Token: {row[2][:30]}...')
    else:
        print(f'ID: {row[0]}, SiteID: {row[1]}, Token: None')

# Check model_availability
print('\n=== Model Availability ===')
cursor.execute('SELECT account_id, model_name, available FROM model_availability LIMIT 30')
for row in cursor.fetchall():
    print(f'AccountID: {row[0]}, Model: {row[1]}, Available: {row[2]}')

# Check account_tokens
print('\n=== Account Tokens ===')
cursor.execute('SELECT id, account_id, name, source FROM account_tokens LIMIT 20')
for row in cursor.fetchall():
    print(f'ID: {row[0]}, AccountID: {row[1]}, Name: {row[2]}, Source: {row[3]}')

# Check settings
print('\n=== Settings ===')
cursor.execute('SELECT key, value FROM settings')
for row in cursor.fetchall():
    print(f'{row[0]}: {row[1][:100]}...' if len(str(row[1])) > 100 else f'{row[0]}: {row[1]}')

conn.close()
