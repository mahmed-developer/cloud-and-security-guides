"""Lab 3: build a JWT, tamper with it, and see which verifier notices."""
import base64, hashlib, hmac, json, os, time

KEY = os.urandom(32)
b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
unb64 = lambda s: base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))
sign = lambda data: b64(hmac.new(KEY, data.encode(), hashlib.sha256).digest())

def issue(claims):
    head = b64(json.dumps({"alg": "HS256", "typ": "JWT"}).encode())
    body = b64(json.dumps(claims).encode())
    return f"{head}.{body}.{sign(head + '.' + body)}"

def read_only(token):                 # WRONG: decoding is not verifying
    return json.loads(unb64(token.split(".")[1]))

def verify(token):                    # RIGHT: algorithm, signature, then claims
    head, body, sig = token.split(".")
    if json.loads(unb64(head)).get("alg") != "HS256":
        raise ValueError("unexpected algorithm")
    if not hmac.compare_digest(sig, sign(f"{head}.{body}")):
        raise ValueError("bad signature")
    claims = json.loads(unb64(body))
    if claims.get("aud") != "invoices-api":
        raise ValueError("token is for another service")
    if claims.get("exp", 0) < time.time():
        raise ValueError("expired")
    return claims

def attempt(label, token):
    try: result = f"accepted, role={verify(token)['role']}"
    except ValueError as e: result = f"rejected: {e}"
    print(f"{label:<14} read_only: role={read_only(token)['role']:<6} verify: {result}")

now = int(time.time())
good = issue({"sub": "alice", "role": "user", "aud": "invoices-api", "exp": now + 900})
head, body, sig = good.split(".")
admin = b64(json.dumps({**read_only(good), "role": "admin"}).encode())
none = b64(json.dumps({"alg": "none"}).encode())
attempt("original", good)
attempt("edited role", f"{head}.{admin}.{sig}")
attempt("alg none", f"{none}.{admin}.")
attempt("expired", issue({"sub": "alice", "role": "user", "aud": "invoices-api", "exp": now - 1}))
attempt("other service", issue({"sub": "alice", "role": "user", "aud": "chat", "exp": now + 900}))
