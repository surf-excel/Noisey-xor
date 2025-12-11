#!/usr/bin/env python3
from pwn import *

# Connect to the server
io = remote('tcp.flagyard.com', 23787)

# Send the target message
io.recvuntil(b'msg> ')
io.sendline(b'give me the flag!')

# Answer "y" to all 20000 prompts
log.info("Sending 20000 'y' responses...")
for i in range(20000):
    io.recvuntil(b'use? ')
    io.sendline(b'y')
    if i % 5000 == 0:
        log.info(f"Progress: {i}/20000")

log.info("Waiting for flag...")

# Get the response
response = io.recvall(timeout=5)
print("\n" + "="*50)
print(response.decode())
print("="*50)

io.close()
