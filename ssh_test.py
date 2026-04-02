import subprocess
import sys

password = "ltboFFNH6410"
host = "38.165.43.138"
cmd = "echo connected && docker --version"

# Use SSH with password via stdin
proc = subprocess.Popen(
    ["ssh", "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null",
     "-o", "PreferredAuthentications=keyboard-interactive", "-p", "22",
     f"root@{host}", cmd],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    universal_newlines=True
)
stdout, _ = proc.communicate(input=f"{password}\n", timeout=10)
print(stdout)
