$ErrorActionPreference = "Continue"

$minimaxKey = "sk-api-cgx15cad3yGznJWvvLEYKX9lchsaG1JCwnGsVwUdATdY8bIi786BcnpMwOqag8cVcX1x3VVoINuCApPM1QZLpEYzeAtMa33s1SdrW6bpSKypibaFTXyHE7g"
$oneApiKey = "sk-Nnp5o3thbtfBURej1kfHkkwzAIhmUQhyUeA7QgqScbVyrr3Y"

function Test-Endpoint {
    param($name, $url, $key, $model, $apiType = "anthropic")
    Write-Host "`n--- $name ---" -ForegroundColor Cyan
    Write-Host "URL: $url"
    
    if ($apiType -eq "anthropic") {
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
    } else {
        $headers = @{
            "Authorization" = "Bearer $key"
            "Content-Type" = "application/json"
        }
        $body = @{
            model = $model
            messages = @(@{ role = "user"; content = "hi" })
            max_tokens = 10
        } | ConvertTo-Json -Compress
    }

    try {
        $resp = Invoke-WebRequest -Uri $url -Method POST -Headers $headers -Body $body -TimeoutSec 15
        Write-Host "Status: $($resp.StatusCode)" -ForegroundColor Green
        $content = $resp.Content | ConvertFrom-Json
        if ($content.PSObject.Properties.Name -contains "model") {
            Write-Host "Model: $($content.model)"
        }
        if ($content.choices) {
            Write-Host "Response: $($content.choices[0].message.content)"
        }
        if ($content.content) {
            $ct = $content.content[0]
            if ($ct.type -eq "text") { Write-Host "Response: $($ct.text)" }
            if ($ct.type -eq "thinking") { Write-Host "(thinking)" }
        }
    } catch {
        Write-Host "Error: $($_.Exception.Message)" -ForegroundColor Red
        if ($_.Exception.Response) {
            Write-Host "HTTP: $($_.Exception.Response.StatusCode.value__)" -ForegroundColor Red
            try {
                $reader = [System.IO.StreamReader]::new($_.Exception.Response.GetResponseStream())
                $bodyErr = $reader.ReadToEnd()
                $reader.Close()
                if ($bodyErr) { Write-Host "Body: $bodyErr" }
            } catch {}
        }
    }
}

# minimax-portal - test different paths
Write-Host "`n====== MINIMAX-PORTAL ======" -ForegroundColor Yellow
$base = "https://api.minimax.io"
Test-Endpoint "M2.7 @ /anthropic/v1/messages" "$base/anthropic/v1/messages" $minimaxKey "MiniMax-M2.7"
Test-Endpoint "M2.7 @ /v1/messages" "$base/v1/messages" $minimaxKey "MiniMax-M2.7"
Test-Endpoint "M2.7 @ /v1/chat/completions" "$base/v1/chat/completions" $minimaxKey "MiniMax-M2.7" "openai"

# One API - test different paths
Write-Host "`n====== ONE API (38.165.43.138) ======" -ForegroundColor Yellow
$oneBase = "http://38.165.43.138:3000"
Test-Endpoint "gpt-5.4 @ /v1/messages" "$oneBase/v1/messages" $oneApiKey "gpt-5.4" "openai"
Test-Endpoint "gpt-5.4 @ /v1/chat/completions" "$oneBase/v1/chat/completions" $oneApiKey "gpt-5.4" "openai"
Test-Endpoint "gpt-5.4 @ /v1/completions" "$oneBase/v1/completions" $oneApiKey "gpt-5.4" "openai"
