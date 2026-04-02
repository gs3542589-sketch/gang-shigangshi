$ErrorActionPreference = "Continue"

function Test-Api {
    param($name, $url, $headers, $body)
    Write-Host "`n--- $name ---" -ForegroundColor Cyan
    try {
        $resp = Invoke-WebRequest -Uri $url -Method POST -Headers $headers -Body $body -TimeoutSec 15
        Write-Host "Status: $($resp.StatusCode)" -ForegroundColor Green
        $content = $resp.Content | ConvertFrom-Json
        if ($content.choices) {
            Write-Host "Response: $($content.choices[0].message.content | Select-Object -First 100)"
        }
        if ($content.model) { Write-Host "Model: $($content.model)" }
        if ($content.error) { Write-Host "Error: $($content.error | ConvertTo-Json -Compress)" }
    } catch {
        Write-Host "Error: $($_.Exception.Message)" -ForegroundColor Red
        if ($_.Exception.Response) {
            Write-Host "HTTP: $($_.Exception.Response.StatusCode.value__)"
            try {
                $reader = [System.IO.StreamReader]::new($_.Exception.Response.GetResponseStream())
                $bodyErr = $reader.ReadToEnd()
                $reader.Close()
                if ($bodyErr) { Write-Host "Body: $($bodyErr | Select-Object -First 200)" }
            } catch {}
        }
    }
}

$minimaxKey = "sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g"
$upstreamKey = "sk-Nnp5o3thbtfBURej1kfHkkwzAIhmUQhyUeA7QgqScbVyrr3Y"
$oneApiToken = "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee"

# Test upstream 公益站 directly
$upHeaders = @{
    "Authorization" = "Bearer $upstreamKey"
    "Content-Type" = "application/json"
}
$upBody = (@{
    model = "gpt-5.4"
    messages = @(@{ role = "user"; content = "hi" })
    max_tokens = 10
} | ConvertTo-Json -Compress)
Test-Api "Upstream 公益站 /v1/chat/completions" "https://api.chengmo.cc.cd/v1/chat/completions" $upHeaders $upBody

# Test One API with correct token
$oneHeaders = @{
    "Authorization" = "Bearer $oneApiToken"
    "Content-Type" = "application/json"
}
$oneBody = (@{
    model = "gpt-5.4"
    messages = @(@{ role = "user"; content = "hi" })
    max_tokens = 10
} | ConvertTo-Json -Compress)
Test-Api "One API token /v1/chat/completions" "http://38.165.43.138:3000/v1/chat/completions" $oneHeaders $oneBody

# Also test One API with upstream key (as a test user key)
$upKeyHeaders = @{
    "Authorization" = "Bearer $upstreamKey"
    "Content-Type" = "application/json"
}
Test-Api "One API upstream-key /v1/chat/completions" "http://38.165.43.138:3000/v1/chat/completions" $upKeyHeaders $oneBody

# MiniMax M2.7
$minHeaders = @{
    "Authorization" = "Bearer $minimaxKey"
    "Content-Type" = "application/json"
}
$minBody = (@{
    model = "MiniMax-M2.7"
    messages = @(@{ role = "user"; content = "hi" })
    max_tokens = 10
} | ConvertTo-Json -Compress)
Test-Api "MiniMax M2.7 /v1/chat/completions" "https://api.minimax.io/v1/chat/completions" $minHeaders $minBody

# MiniMax M2.7-highspeed
$minBody2 = (@{
    model = "MiniMax-M2.7-highspeed"
    messages = @(@{ role = "user"; content = "hi" })
    max_tokens = 10
} | ConvertTo-Json -Compress)
Test-Api "MiniMax M2.7-highspeed /v1/chat/completions" "https://api.minimax.io/v1/chat/completions" $minHeaders $minBody2
