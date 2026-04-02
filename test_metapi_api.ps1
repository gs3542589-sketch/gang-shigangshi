$hdrs = @{
    'Authorization' = 'Bearer change-me-admin-token'
    'Content-Type' = 'application/json'
}

try {
    $r = Invoke-RestMethod -Uri 'http://38.165.43.138:4000/api/stats/dashboard' -Headers $hdrs -TimeoutSec 10
    Write-Host "Dashboard Response:"
    $r | ConvertTo-Json -Depth 5
} catch {
    Write-Host "Error: $($_.Exception.Message)"
    try {
        $r2 = Invoke-WebRequest -Uri 'http://38.165.43.138:4000/api/stats/dashboard' -Headers $hdrs -TimeoutSec 10
        Write-Host "Status:" $r2.StatusCode
        Write-Host "Content:" $r2.Content
    } catch {
        Write-Host "WebRequest Error: $($_.Exception.Message)"
    }
}
