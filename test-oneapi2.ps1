$body = @{
    model = "gpt-5.4"
    messages = @(@{ role = "user"; content = "hi" })
    max_tokens = 5
} | ConvertTo-Json -Compress

$headers = @{
    "Authorization" = "Bearer dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee"
    "Content-Type" = "application/json"
}

try {
    $resp = Invoke-WebRequest -Uri "http://38.165.43.138:3000/v1/chat/completions" -Method POST -Headers $headers -Body $body -TimeoutSec 15
    Write-Host "Status:" $resp.StatusCode
    Write-Host "Response:" $resp.Content
} catch {
    Write-Host "Error:" $_.Exception.Message
    if ($_.Exception.Response) {
        Write-Host "HTTP:" $_.Exception.Response.StatusCode.value__
        try {
            $reader = [System.IO.StreamReader]::new($_.Exception.Response.GetResponseStream())
            $bodyErr = $reader.ReadToEnd()
            $reader.Close()
            Write-Host "Body:" $bodyErr
        } catch {}
    }
}
