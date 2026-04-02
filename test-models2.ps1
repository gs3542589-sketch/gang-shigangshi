# Deep dive on failing providers

# Test metapi with proper auth
Write-Host "=== metapi - direct key test ==="
try {
    $r = Invoke-WebRequest -Uri 'https://llm.hytriu.cn/v1/chat/completions' -Method POST -Headers @{
        'Authorization'='Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'
        'Content-Type'='application/json'
    } -Body '{"model":"gpt-4","max_tokens":5,"messages":[{"role":"user","content":"hi"}]}' -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(400, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# Check metapi website for correct endpoint
Write-Host "`n=== metapi website check ==="
try {
    $r = Invoke-WebRequest -Uri 'https://www.hytriu.cn' -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# minimax-portal: try with different endpoint format
Write-Host "`n=== minimax-portal: try OpenAI format ==="
try {
    $body = '{"model":"MiniMax-Large","max_tokens":10,"messages":[{"role":"user","content":"hi"}]}'
    $r = Invoke-WebRequest -Uri 'https://api.minimax.io/v1/chat/completions' -Method POST -Headers @{
        'Authorization'='Bearer sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
        'Content-Type'='application/json'
    } -Body $body -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(400, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# minimax-portal: check API key validity via their own endpoint
Write-Host "`n=== minimax-portal: account/balance check ==="
try {
    $r = Invoke-WebRequest -Uri 'https://api.minimax.io/anthropic/v1/account' -Headers @{
        'Authorization'='Bearer sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
        'x-api-key'='sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
    } -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(300, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# Test One API chat (real traffic test)
Write-Host "`n=== One API chat completion test ==="
try {
    $body = '{"model":"gpt-5.4","max_tokens":20,"messages":[{"role":"user","content":"say hi"}]}'
    $r = Invoke-WebRequest -Uri 'http://38.165.43.138:3000/v1/chat/completions' -Method POST -Headers @{
        'Authorization'='Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee'
        'Content-Type'='application/json'
    } -Body $body -TimeoutSec 15
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(500, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }
