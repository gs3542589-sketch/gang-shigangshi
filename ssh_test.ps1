$secPassword = ConvertTo-SecureString 'ltboFFNH6410' -AsPlainText -Force
$credential = New-Object System.Management.Automation.PSCredential ('root', $secPassword)
try {
    Invoke-Command -ComputerName '38.165.43.138' -Credential $credential -ScriptBlock { hostname; docker ps --format '{{.Names}}' } -Port 22 -TimeoutSec 15 -ErrorAction Stop
    Write-Output 'SSH_CONNECTION_OK'
} catch {
    Write-Output "SSH_ERROR: $($_.Exception.Message)"
}
