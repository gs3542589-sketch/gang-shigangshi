try {
    $r = Invoke-WebRequest -Uri 'http://38.165.43.138:3000/' -TimeoutSec 5
    Write-Host "One API Status: $($r.StatusCode)"
    Write-Host $r.Content.Substring(0, [Math]::Min(300, $r.Content.Length))
} catch {
    Write-Host "Error: $($_.Exception.Message)"
}
