# Full test of all available endpoints
$results = @()

# 1. One API direct
try {
    $body = @{model="gpt-5.4"; messages=@(@{role="user"; content="hi"}); max_tokens=3} | ConvertTo-Json -Compress
    $r = Invoke-WebRequest -Uri "http://38.165.43.138:3000/v1/chat/completions" -Method Post -Headers @{"Authorization"="Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee"; "Content-Type"="application/json"} -Body $body -TimeoutSec 10 -ErrorAction SilentlyContinue
    $results += "One API gpt-5.4: HTTP $($r.StatusCode)"
    if ($r.StatusCode -eq 200) { $results += "  → $(($r.Content | ConvertFrom-Json).choices[0].message.content.Substring(0,[Math]::Min(50,($r.Content | ConvertFrom-Json).choices[0].message.content.Length)))" }
} catch { $results += "One API gpt-5.4: ERR $($_.Exception.Response.StatusCode.value__)" }

# 2. Metapi MiniMax-M2.7 (CP key)
try {
    $body = @{model="MiniMax-M2.7"; messages=@(@{role="user"; content="hi"}); max_tokens=3} | ConvertTo-Json -Compress
    $r = Invoke-WebRequest -Uri "http://38.165.43.138:4000/v1/chat/completions" -Method Post -Headers @{"Authorization"="Bearer new-proxy-token-12345678901234567890"; "Content-Type"="application/json"} -Body $body -TimeoutSec 10 -ErrorAction SilentlyContinue
    $results += "Metapi MiniMax-M2.7: HTTP $($r.StatusCode)"
    if ($r.StatusCode -eq 200) { $results += " → OK" }
} catch { $results += "Metapi MiniMax-M2.7: ERR $($_.Exception.Response.StatusCode.value__)" }

# 3. Metapi M2.7-highspeed (海翠鸟)
try {
    $body = @{model="MiniMax-M2.7-highspeed"; messages=@(@{role="user"; content="hi"}); max_tokens=3} | ConvertTo-Json -Compress
    $r = Invoke-WebRequest -Uri "http://38.165.43.138:4000/v1/chat/completions" -Method Post -Headers @{"Authorization"="Bearer new-proxy-token-12345678901234567890"; "Content-Type"="application/json"} -Body $body -TimeoutSec 10 -ErrorAction SilentlyContinue
    $results += "Metapi M2.7-highspeed: HTTP $($r.StatusCode)"
    if ($r.StatusCode -eq 200) { $results += " → OK" }
} catch { $results += "Metapi M2.7-highspeed: ERR $($_.Exception.Response.StatusCode.value__)" }

# 4. Metapi gpt-5.4
try {
    $body = @{model="gpt-5.4"; messages=@(@{role="user"; content="hi"}); max_tokens=3} | ConvertTo-Json -Compress
    $r = Invoke-WebRequest -Uri "http://38.165.43.138:4000/v1/chat/completions" -Method Post -Headers @{"Authorization"="Bearer new-proxy-token-12345678901234567890"; "Content-Type"="application/json"} -Body $body -TimeoutSec 10 -ErrorAction SilentlyContinue
    $results += "Metapi gpt-5.4: HTTP $($r.StatusCode)"
    if ($r.StatusCode -eq 200) { $results += " → OK" }
} catch { $results += "Metapi gpt-5.4: ERR $($_.Exception.Response.StatusCode.value__)" }

# 5. DeepSeek
try {
    $body = @{model="deepseek-chat"; messages=@(@{role="user"; content="hi"}); max_tokens=3} | ConvertTo-Json -Compress
    $r = Invoke-WebRequest -Uri "https://api.deepseek.com/v1/chat/completions" -Method Post -Headers @{"Authorization"="Bearer sk-686f501832304c699f144d4f132ba167"; "Content-Type"="application/json"} -Body $body -TimeoutSec 8 -ErrorAction SilentlyContinue
    $results += "DeepSeek: HTTP $($r.StatusCode)"
    if ($r.StatusCode -eq 200) { $results += " → OK (收费)" }
} catch { $results += "DeepSeek: ERR $($_.Exception.Response.StatusCode.value__)" }

# 6. TokenLand
try {
    $body = @{model="MiniMax-M2.7-highspeed"; messages=@(@{role="user"; content="hi"}); max_tokens=3} | ConvertTo-Json -Compress
    $r = Invoke-WebRequest -Uri "https://api.mytokenland.com/v1/chat/completions" -Method Post -Headers @{"Authorization"="Bearer sk-YYR5Wr23vfpEvBX9CmR5LIky9reZKVV8lxgNYhQpSKIUn2XX"; "Content-Type"="application/json"} -Body $body -TimeoutSec 8 -ErrorAction SilentlyContinue
    $results += "TokenLand: HTTP $($r.StatusCode)"
    if ($r.StatusCode -eq 200) { $results += " → OK (收费)" }
} catch { $results += "TokenLand: ERR $($_.Exception.Response.StatusCode.value__)" }

foreach ($r in $results) { Write-Host $r }
