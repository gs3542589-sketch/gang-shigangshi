$body = (@{
    model = "gpt-5.4"
    messages = @(@{ role = "user"; content = "test" })
    max_tokens = 5
} | ConvertTo-Json -Compress)

$headers = @{
    "Authorization" = "Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee"
    "Content-Type" = "application/json"
}

try {
    $resp = Invoke-WebRequest -Uri "http://38.165.43.138:3000/v1/chat/completions" -Method POST -Headers $headers -Body $body -TimeoutSec 10
    Write-Host "Status:" $resp.StatusCode
    $c = $resp.Content | ConvertFrom-Json
    Write-Host "Model:" $c.model
    Write-Host "Response:" $c.choices[0].message.content
} catch {
    Write-Host "Error:" $_.Exception.Message
}
