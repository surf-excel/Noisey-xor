#!/usr/bin/env python3
from pwn import *

context.log_level = 'error'

def query_server(msg, num_times=10):
    """Send same message multiple times and collect responses"""
    responses = []
    
    for i in range(num_times):
        io = remote('tcp.flagyard.com', 23787)
        io.recvuntil(b'msg> ')
        io.sendline(msg.encode())
        
        try:
            response = io.recvline(timeout=2).decode().strip()
            responses.append(response)
            print(f"Try {i+1}: {response}")
        except:
            responses.append("")
        
        io.close()
    
    return responses

# Test with a simple message
print("="*50)
print("Testing with 'HELLO':")
print("="*50)
responses = query_server("HELLO", 5)

print("\n" + "="*50)
print("Testing with 'FLAG':")
print("="*50)
responses = query_server("FLAG", 5)

print("\n" + "="*50)
print("Testing with 'give me the flag':")
print("="*50)
responses = query_server("give me the flag", 5)
