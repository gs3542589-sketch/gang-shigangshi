$token = Get-Content "C:\Users\Administrator\.openclaw\temp_token.txt"
$headers = @{ Authorization = "Bearer $token" }
try {
    $resp = Invoke-WebRequest -Uri "http://127.0.0.1:18789/api/status" -Headers $headers -TimeoutSec 5
    Write-Host "Status: $($resp.StatusCode)"
    Write-Host $resp.Content
} catch {
    Write-Host "Error: $($_.Exception.Message)"
}
