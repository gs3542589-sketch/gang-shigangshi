$ErrorActionPreference = "Continue"

$minimaxKey = "sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g"

function Test-Api {
    param($name, $url, $headers, $bodyStr)
    Write-Host "`n--- $name ---" -ForegroundColor Cyan
    try {
        $resp = Invoke-WebRequest -Uri $url -Method POST -Headers $headers -Body $bodyStr -TimeoutSec 20
        Write-Host "Status: $($resp.StatusCode)" -ForegroundColor Green
        $content = $resp.Content | ConvertFrom-Json
        if ($content.choices) {
            Write-Host "Response: $($content.choices[0].message.content | Select-Object -First 100)"
            Write-Host "Model: $($content.model)"
        }
        if ($content.error) { Write-Host "Error: $($content.error.message)" -ForegroundColor Red }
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

$headers = @{
    "Authorization" = "Bearer $minimaxKey"
    "Content-Type" = "application/json"
}

# Try different model names with MiniMax
$models = @("MiniMax-M2.7", "MiniMax-M2.7-highspeed", "MiniMax-M2.7-FC", "M2.7", "M2.7-highspeed")
$url = "https://api.minimax.io/v1/chat/completions"

foreach ($model in $models) {
    $body = (@{
        model = $model
        messages = @(@{ role = "user"; content = "hi" })
        max_tokens = 10
    } | ConvertTo-Json -Compress)
    Test-Api "Model: $model" $url $headers $body
    Start-Sleep -Seconds 2
}
