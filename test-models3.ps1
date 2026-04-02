# VPS connectivity and One API upstream test

# Ping test to VPS
Write-Host "=== VPS (38.165.43.138) connectivity ==="
try {
    $r = Test-Connection -ComputerName '38.165.43.138' -Count 3 -TimeoutSeconds 5
    $r | Format-Table -AutoSize
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# One API - check if it's running
Write-Host "`n=== One API basic connectivity ==="
try {
    $r = Invoke-WebRequest -Uri 'http://38.165.43.138:3000/' -TimeoutSec 5
    Write-Host "Status: $($r.StatusCode)"
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# One API - try without auth
Write-Host "`n=== One API without auth ==="
try {
    $r = Invoke-WebRequest -Uri 'http://38.165.43.138:3000/v1/models' -TimeoutSec 8
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(200, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# Check the upstream公益站 is alive?
Write-Host "`n=== Upstream (公益站 api.chengmo.cc.cd) ==="
try {
    $r = Invoke-WebRequest -Uri 'https://api.chengmo.cc.cd/v1/models' -TimeoutSec 8
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(200, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# minimax-portal: test with correct OpenAI format
Write-Host "`n=== minimax-portal: OpenAI chat format ==="
try {
    $body = '{"model":"MiniMax-Large","max_tokens":5,"messages":[{"role":"user","content":"hi"}]}'
    $r = Invoke-WebRequest -Uri 'https://api.minimax.io/v1/chat/completions' -Method POST -Headers @{
        'Authorization'='Bearer sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
        'Content-Type'='application/json'
    } -Body $body -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(500, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }

# minimax-portal: what models does it say it has?
Write-Host "`n=== minimax-portal: what models exist ==="
try {
    $r = Invoke-WebRequest -Uri 'https://api.minimax.io/anthropic/v1/models' -Headers @{
        'Authorization'='Bearer sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
        'x-api-key'='sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g'
    } -TimeoutSec 10
    Write-Host "Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(500, $r.Content.Length))
} catch { Write-Host "ERROR: $($_.Exception.Message)" }
