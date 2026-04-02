import json
import urllib.request
import sys

host = "38.165.43.138"
proxy_token = "change-me-proxy-sk-token"

models_to_test = ["gpt-4o-mini", "gpt-4o", "claude-3-haiku-20240307", "MiniMax-M2.7", "MiniMax-Text-01"]

for model in models_to_test:
    req_data = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "say hi"}],
        "max_tokens": 10
    }).encode()
    
    req = urllib.request.Request(
        f"http://{host}:4000/v1/chat/completions",
        data=req_data,
        headers={
            "Authorization": f"Bearer {proxy_token}",
            "Content-Type": "application/json"
        }
    )
    
    try:
        resp = urllib.request.urlopen(req, timeout=5)
        result = json.loads(resp.read().decode())
        content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
        print(f"[OK] {model}: {content}")
    except Exception as e:
        err = str(e)
        if "503" in err:
            print(f"[NO CHANNEL] {model}")
        elif "404" in err:
            print(f"[NOT FOUND] {model}")
        else:
            print(f"[FAIL] {model}: {err[:80]}")
