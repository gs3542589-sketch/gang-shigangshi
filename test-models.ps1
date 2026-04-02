# Test 1: metapi-relay (海翠鸟)
Write-Host "=== metapi-relay (llm.hytriu.cn) ==="
try {
    $r = Invoke-WebRequest -Uri 'https://llm.hytriu.cn/v1/models' -Headers @{'Authorization'='Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'} -TimeoutSec 8
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(400, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# Test 2: minimax-portal
Write-Host "`n=== minimax-portal ==="
try {
    $body = '{"model":"MiniMax-Large","max_tokens":10,"messages":[{"role":"user","content":"hi"}]}'
    $r = Invoke-WebRequest -Uri 'https://api.minimax.io/anthropic/v1/messages' -Method POST -Headers @{
        'Authorization'='Bearer sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
        'x-api-key'='sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
        'anthropic-version'='2023-06-01'
        'Content-Type'='application/json'
    } -Body $body -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(400, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# Test 3: tokenland
Write-Host "`n=== tokenland (api.mytokenland.com) ==="
try {
    $r = Invoke-WebRequest -Uri 'https://api.mytokenland.com/v1/models' -Headers @{'Authorization'='Bearer test'} -TimeoutSec 8
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(300, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# Test 4: One API (chengmo-relay)
Write-Host "`n=== chengmo-relay (VPS One API) ==="
try {
    $r = Invoke-WebRequest -Uri 'http://38.165.43.138:3000/v1/models' -Headers @{'Authorization'='Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee'} -TimeoutSec 8
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(300, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# Test 5: DeepSeek
Write-Host "`n=== DeepSeek ==="
try {
    $body = '{"model":"deepseek-chat","max_tokens":10,"messages":[{"role":"user","content":"hi"}]}'
    $r = Invoke-WebRequest -Uri 'https://api.deepseek.com/chat/completions' -Method POST -Headers @{
        'Authorization'='Bearer sk-686f501832304c699f144d4f132ba167'
        'Content-Type'='application/json'
    } -Body $body -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(400, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }
