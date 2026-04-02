import subprocess
import sys
import time
import select
import os

# Set up PTY
import pty
import termios
import tty

master, slave = pty.openpty()

password = "gqgzDMFM0962\n"

proc = subprocess.Popen(
    ["ssh", "-o", "StrictHostKeyChecking=no", "-o", "PreferredAuthentications=password", 
     "-o", "PubkeyAuthentication=no", "-o", "ConnectTimeout=15",
     "root@38.165.43.138", "echo", "SSH_SUCCESS"],
    stdin=slave,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    close_fds=True
)

os.close(slave)

time.sleep(2)

# Check if password prompt appeared
ready = select.select([master], [], [], 5)
if ready[0]:
    output = os.read(master, 4096).decode('utf-8', errors='replace')
    print(f"OUTPUT BEFORE PASSWORD: {output}")
    if "password:" in output.lower():
        # Send password
        os.write(master, password.encode())
        time.sleep(3)
        
        ready2 = select.select([master], [], [], 5)
        if ready2[0]:
            output2 = os.read(master, 8192).decode('utf-8', errors='replace')
            print(f"OUTPUT AFTER PASSWORD: {output2}")
        else:
            print("NO OUTPUT AFTER PASSWORD")
    else:
        print("NO PASSWORD PROMPT FOUND")
else:
    print("NO OUTPUT BEFORE PASSWORD")

# Try to read more
try:
    import fcntl
    import os
    flags = fcntl.fcntl(master, fcntl.F_GETFL)
    fcntl.fcntl(master, fcntl.F_SETFL, flags | os.O_NONBLOCK)
    time.sleep(2)
    try:
        more = os.read(master, 4096).decode('utf-8', errors='replace')
        if more:
            print(f"MORE OUTPUT: {more}")
    except:
        pass
except:
    pass

proc.terminate()
os.close(master)
print(f"EXIT CODE: {proc.poll()}")
