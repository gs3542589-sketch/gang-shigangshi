$ErrorActionPreference = "Continue"
$authFile = "C:\Users\Administrator\.openclaw\auth-profiles.json"
$auth = Get-Content $authFile | ConvertFrom-Json
$profile = $auth.profiles.'minimax-portal:default'
$apiKey = $profile.apiKey
Write-Host "minimax-portal API key found: $($apiKey.Substring(0, [Math]::Min(10, $apiKey.Length)))..."

$headers = @{
    "Authorization" = "Bearer $apiKey"
    "Content-Type" = "application/json"
    "anthropic-version" = "2023-06-01"
}
$body = @{
    model = "MiniMax-M2.7"
    messages = @(@{ role = "user"; content = "hi" })
    max_tokens = 10
} | ConvertTo-Json -Compress

try {
    $resp = Invoke-WebRequest -Uri "https://api.minimax.io/anthropic/v1/messages" -Method POST -Headers $headers -Body $body -TimeoutSec 15
    Write-Host "Status: $($resp.StatusCode)"
    $content = $resp.Content | ConvertFrom-Json
    Write-Host "Response: $($content | ConvertTo-Json -Compress)"
} catch {
    Write-Host "Error: $($_.Exception.Message)"
    if ($_.Exception.Response) {
        Write-Host "Status: $($_.Exception.Response.StatusCode.value__)"
        $reader = [System.IO.StreamReader]::new($_.Exception.Response.GetResponseStream())
        $respBody = $reader.ReadToEnd()
        $reader.Close()
        Write-Host "Body: $respBody"
    }
}
