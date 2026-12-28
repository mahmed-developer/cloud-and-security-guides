"""Lab 5: three crypto mistakes you can see. Needs the openssl command."""
import hashlib, hmac, os, subprocess, time

print("1. ECB leaks patterns")
block = b"PAY ALICE $100.."                       # exactly 16 bytes
key, iv = os.urandom(16).hex(), os.urandom(16).hex()
for mode, extra in (("ecb", []), ("ctr", ["-iv", iv])):
    out = subprocess.run(["openssl", "enc", f"-aes-128-{mode}", "-K", key, *extra],
                         input=block * 3, capture_output=True, check=True).stdout
    print("  ", mode, *[out[i:i + 16].hex()[:12] for i in (0, 16, 32)])

print("2. A plain hash is not a seal")
secret, msg = os.urandom(32), b"amount=100"
tag = hmac.new(secret, msg, hashlib.sha256).hexdigest()
evil = b"amount=999"
print("   attacker recomputes sha256:", hashlib.sha256(evil).hexdigest()[:12], "(looks valid)")
print("   HMAC check on the change:  ",
      hmac.compare_digest(tag, hmac.new(secret, evil, hashlib.sha256).hexdigest()))

print("3. Fast hashes are bad for passwords")
def rate(fn, seconds=1.0):
    n, start = 0, time.perf_counter()
    while time.perf_counter() - start < seconds:
        fn(); n += 1
    return n / (time.perf_counter() - start)
salt = os.urandom(16)
sha = rate(lambda: hashlib.sha256(salt + b"guess").digest())
scr = rate(lambda: hashlib.scrypt(b"guess", salt=salt, n=2**17, r=8, p=1, maxmem=2**28))
print(f"   sha256 {sha:>12,.0f} guesses/s on one core")
print(f"   scrypt {scr:>12,.1f} guesses/s on one core")
