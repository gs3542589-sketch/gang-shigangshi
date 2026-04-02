try {
    $r = Invoke-WebRequest -Uri 'http://38.165.43.138:3000' -TimeoutSec 5
    Write-Host "One API Web Status: $($r.StatusCode)"
} catch {
    Write-Host "One API Web Error: $($_.Exception.Message)"
}

try {
    $r2 = Invoke-WebRequest -Uri 'http://38.165.43.138:3000/api/status' -TimeoutSec 5
    Write-Host "One API API Status: $($r2.StatusCode)"
} catch {
    Write-Host "One API API Error: $($_.Exception.Message)"
}
