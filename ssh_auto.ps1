param([string]$Host, [string]$User, [string]$Pass, [string]$Cmd)
$secPass = ConvertTo-SecureString $Pass -AsPlainText -Force
$cred = New-Object System.Management.Automation.PSCredential($User, $secPass)
$proc = Start-Process ssh -ArgumentList "-o StrictHostKeyChecking=no -o ConnectTimeout=10 $User@$Host $Cmd" -NoNewWindow -PassThru -Wait -RedirectStandardOutput "$env:TEMP\ssh_out.txt" -RedirectStandardError "$env:TEMP\ssh_err.txt"
if ($proc.ExitCode -eq 0) { Get-Content "$env:TEMP\ssh_out.txt" }
else { Write-Host "EXIT_CODE: $($proc.ExitCode)"; Get-Content "$env:TEMP\ssh_err.txt" }
