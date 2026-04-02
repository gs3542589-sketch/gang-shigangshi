$ErrorActionPreference = "Continue"
$password = "ltboFFNH6410"

# Try to add the SSH key to the VPS
$pubKey = Get-Content "C:\Users\Administrator\.ssh\id_rsa.pub"

# Use SSH with password via stdin
$cmd = "mkdir -p ~/.ssh && echo '$pubKey' >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys && echo 'Key added successfully'"
$cmd | sshpass -p $password ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@38.165.43.138 $cmd 2>&1
