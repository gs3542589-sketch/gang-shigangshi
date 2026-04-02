$pass = ConvertTo-SecureString 'ltboFFNH6410' -AsPlainText -Force
$creds = New-Object System.Management.Automation.PSCredential('root', $pass)
Invoke-Command -ComputerName '38.165.43.138' -Credential $creds -ScriptBlock {
    Write-Host "=== Connected to VPS ==="
    docker ps --format '{{.Names}} {{.Status}}'
    Write-Host "`n=== One API logs ==="
    docker logs one-api --tail 30 2>&1
    Write-Host "`n=== Last logins ==="
    last -10 2>&1
} -Verbose -ErrorAction Continue 2>&1 | Select-Object -First 50
