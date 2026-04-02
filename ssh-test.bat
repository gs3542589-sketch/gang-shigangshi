@echo off
echo ltboFFNH6410 | ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o PreferredAuthentications=password -o NumberOfPasswordPrompts=1 root@38.165.43.138 "echo connected && docker --version" 2>&1
