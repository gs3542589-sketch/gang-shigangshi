$ErrorActionPreference = "Continue"
$conf = Get-Content "C:\Users\Administrator\.openclaw\openclaw.json" | ConvertFrom-Json
$apiKey = $conf.models.providers.tokenland.apiKey
Write-Host "TokenLand API key prefix: $($apiKey.Substring(0, [Math]::Min(15, $apiKey.Length)))..."

$headers = @{
    "Authorization" = "Bearer $apiKey"
    "Content-Type" = "application/json"
    "anthropic-version" = "2023-06-01"
}
$body = @{
    model = "MiniMax-M2.7-highspeed"
    messages = @(@{ role = "user"; content = "hi" })
    max_tokens = 10
} | ConvertTo-Json -Compress

try {
    $resp = Invoke-WebRequest -Uri "https://api.mytokenland.com/v1/messages" -Method POST -Headers $headers -Body $body -TimeoutSec 15
    Write-Host "Status:" $resp.StatusCode
    $content = $resp.Content | ConvertFrom-Json
    Write-Host "Response: $($content | ConvertTo-Json -Compress)"
} catch {
    Write-Host "Error: $($_.Exception.Message)"
    if ($_.Exception.Response) {
        Write-Host "Status: $($_.Exception.Response.StatusCode.value__)"
        try {
            $reader = [System.IO.StreamReader]::new($_.Exception.Response.GetResponseStream())
            $respBody = $reader.ReadToEnd()
            $reader.Close()
            Write-Host "Body: $respBody"
        } catch {}
    }
}
