import urllib.request
import json

try:
    req = urllib.request.urlopen('http://38.165.43.138:4000/v1/models', timeout=10)
    data = json.loads(req.read().decode())
    print(json.dumps(data, indent=2, ensure_ascii=False))
except Exception as e:
    print(f"Error: {e}")
