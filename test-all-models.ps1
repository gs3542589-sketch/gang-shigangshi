$ErrorActionPreference = "Continue"

function Test-Model {
    param($name, $url, $key, $model)
    Write-Host "`n=== $name ===" -ForegroundColor Cyan
    $headers = @{
        "Authorization" = "Bearer $key"
        "Content-Type" = "application/json"
        "anthropic-version" = "2023-06-01"
    }
    $body = @{
        model = $model
        messages = @(@{ role = "user"; content = "hi" })
        max_tokens = 10
    } | ConvertTo-Json -Compress

    try {
        $resp = Invoke-WebRequest -Uri $url -Method POST -Headers $headers -Body $body -TimeoutSec 15
        $content = $resp.Content | ConvertFrom-Json
        Write-Host "Status: $($resp.StatusCode) | Model: $($content.model) | Content type: $($content.content[0].type)"
    } catch {
        Write-Host "Error: $($_.Exception.Message)"
        if ($_.Exception.Response) {
            Write-Host "HTTP Status: $($_.Exception.Response.StatusCode.value__)"
            try {
                $reader = [System.IO.StreamReader]::new($_.Exception.Response.GetResponseStream())
                $respBody = $reader.ReadToEnd()
                $reader.Close()
                Write-Host "Body: $respBody"
            } catch {}
        }
    }
}

$minimaxKey = "sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g"
$oneApiKey = "sk-Nnp5o3thbtfBURej1kfHkkwzAIhmUQhyUeA7QgqScbVyrr3Y"
$oneApiUrl = "http://38.165.43.138:3000/v1/messages"

Write-Host "Testing minimax-portal API..." -ForegroundColor Yellow
Test-Model "minimax-portal MiniMax-M2.7" "https://api.minimax.io/anthropic/v1/messages" $minimaxKey "MiniMax-M2.7"
Test-Model "minimax-portal MiniMax-M2.7-highspeed" "https://api.minimax.io/anthropic/v1/messages" $minimaxKey "MiniMax-M2.7-highspeed"
Test-Model "minimax-portal MiniMax-Text-01" "https://api.minimax.io/anthropic/v1/messages" $minimaxKey "MiniMax-Text-01"

Write-Host "`nTesting One API (chengmo-relay)..." -ForegroundColor Yellow
Test-Model "One API gpt-5.4" $oneApiUrl $oneApiKey "gpt-5.4"
Test-Model "One API gpt-5.4-mini" $oneApiUrl $oneApiKey "gpt-5.4-mini"
