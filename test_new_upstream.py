import urllib.request
import json

key = "sk-xGkioqIKsJcjXHgENVSV0Mq030elZQ5x5l3eQZg7IPaVzpQ8"
url = "https://llm.hytriu.cn/v1"

models_to_test = [
    "MiniMax-M2.7-highspeed",
    "MiniMax-M2.5-highspeed",
    "MiniMax-M2.7",
    "gpt-4o-mini"
]

for model in models_to_test:
    print(f"\n=== Test: {model} ===")
    req_data = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "say hi"}],
        "max_tokens": 10
    }).encode()

    req = urllib.request.Request(
        f"{url}/chat/completions",
        data=req_data,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
    )

    try:
        resp = urllib.request.urlopen(req, timeout=15)
        result = json.loads(resp.read().decode())
        content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
        print(f"OK: {content}")
        print(f"Model: {result.get('model', '')}")
    except Exception as e:
        err_body = ""
        if hasattr(e, 'read'):
            err_body = e.read().decode()[:200]
        print(f"Error: {str(e)[:60]}")
        if err_body:
            print(f"Body: {err_body}")
