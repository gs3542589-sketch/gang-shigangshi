try {
    $tcp = New-Object System.Net.Sockets.TcpClient
    $tcp.Connect("38.165.43.138", 4000)
    $tcp.Close()
    Write-Host "Port 4000: OPEN" -ForegroundColor Green
} catch {
    Write-Host "Port 4000: CLOSED - $($_.Exception.Message)" -ForegroundColor Red
}

try {
    $tcp2 = New-Object System.Net.Sockets.TcpClient
    $tcp2.Connect("38.165.43.138", 3000)
    $tcp2.Close()
    Write-Host "Port 3000: OPEN" -ForegroundColor Green
} catch {
    Write-Host "Port 3000: CLOSED - $($_.Exception.Message)" -ForegroundColor Red
}
