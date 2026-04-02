@echo off
curl -s -X POST "http://38.165.43.138:3000/v1/chat/completions" ^
  -H "Content-Type: application/json" ^
  -H "Authorization: Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee" ^
  -d "{\"model\":\"gpt-5.4\",\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}],\"max_tokens\":5}" ^
  --max-time 20
