import urllib.request
import json

# Try with management token
token = 'change-me-admin-token'
url = 'http://38.165.43.138:4000/api/v1/channels'

try:
    req = urllib.request.urlopen(
        urllib.request.Request(url, 
            headers={'Authorization': f'Bearer {token}'}),
        timeout=10
    )
    data = json.loads(req.read().decode())
    print(json.dumps(data, indent=2, ensure_ascii=False)[:3000])
except Exception as e:
    print(f"Error: {e}")
    
# Also try models endpoint
try:
    req2 = urllib.request.urlopen(
        urllib.request.Request('http://38.165.43.138:4000/v1/models',
            headers={'Authorization': f'Bearer {token}'}),
        timeout=10
    )
    data2 = json.loads(req2.read().decode())
    print("\nModels:", json.dumps(data2, indent=2, ensure_ascii=False)[:2000])
except Exception as e:
    print(f"Models Error: {e}")
