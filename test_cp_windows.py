import urllib.request
import urllib.error
import json

url = 'http://38.165.43.138:4000/v1/chat/completions'
token = 'new-proxy-token-12345678901234567890'

data = {
    'model': 'MiniMax-M2.7',
    'messages': [{'role': 'user', 'content': 'say hello in 3 words'}],
    'max_tokens': 20
}

req = urllib.request.Request(
    url,
    data=json.dumps(data).encode('utf-8'),
    headers={
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    },
    method='POST'
)

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        result = json.loads(resp.read().decode('utf-8'))
        print("SUCCESS!")
        print(f"Model: {result.get('model')}")
        print(f"Response: {result['choices'][0]['message']['content'][:100]}")
        print(f"Usage: {result.get('usage')}")
except urllib.error.HTTPError as e:
    print(f"HTTP Error {e.code}: {e.read().decode()[:300]}")
except Exception as e:
    print(f"Error: {e}")
