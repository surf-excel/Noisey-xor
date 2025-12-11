import random

def berlekamp_massey(s):
    N = len(s)
    b = [1]
    c = [1]
    L = 0
    m = -1
    for n in range(N):
        d = 0
        for i in range(L + 1):
            d ^= c[i] & s[n - i]
        if d == 1:
            t = c[:]
            p = [0] * (n - m) + b
            # c = c XOR p
            if len(c) < len(p):
                c += [0] * (len(p) - len(c))
            for i in range(len(p)):
                c[i] ^= p[i]
            if L <= n / 2:
                L = n + 1 - L
                m = n
                b = t
    return c

print("Generating bits...")
# Generate sequence
random.seed(1337) 
bits = []
# We need enough bits. 40000 is safe for degree ~20000.
for _ in range(40000):
    rb = random.randbytes(17)
    bit = rb[0] & 1
    bits.append(bit)

print("Running Berlekamp-Massey...")
coeffs = berlekamp_massey(bits)
L = len(coeffs) - 1
print(f"Degree: {L}")

# Verify on noises
print("Verifying on noises...")
random.seed(12345) # Different seed
noises = []
# We need L+1 noises to test one window
for _ in range(L + 1):
    noises.append(random.randbytes(17))

# The relation is sum_{i=0}^L c[i] * s[n-i] = 0
# So sum_{i=0}^L c[i] * Noise[L-i] should be 0
# Let's compute this sum.

res = bytearray(17)
for i in range(len(coeffs)):
    if coeffs[i]:
        # XOR with noises[L - i]
        idx = L - i
        # print(f"XORing index {idx}")
        for b_idx in range(17):
            res[b_idx] ^= noises[idx][b_idx]

print(f"XOR sum: {res.hex()}")

if res == bytes(17):
    print("SUCCESS! Coefficients found.")
    # Save coefficients to a file
    with open("coeffs.txt", "w") as f:
        # We want to apply these to the FIRST L+1 iterations.
        # The coefficient for Noise[k] corresponds to c[L-k].
        # So we save the list of choices for indices 0 to L.
        # choice[k] = c[L-k]
        choices = []
        for k in range(L + 1):
            choices.append(coeffs[L-k])
        f.write("".join(map(str, choices)))
else:
    print("FAILURE.")
