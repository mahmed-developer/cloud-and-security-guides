"""Lab 8: replay the idea behind the Capital One breach on your own machine.
A fake metadata service and a "URL preview" feature, both on 127.0.0.1."""
import secrets, threading, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKENS, REQUIRE_TOKEN = set(), False
ROLE = "/latest/meta-data/iam/security-credentials/web-role"

class FakeMetadata(BaseHTTPRequestHandler):
    def reply(self, code, body=""):
        self.send_response(code); self.end_headers(); self.wfile.write(body.encode())
    def do_PUT(self):                                   # IMDSv2: get a token first
        if self.path == "/latest/api/token" and self.headers.get(
                "X-aws-ec2-metadata-token-ttl-seconds"):
            TOKENS.add(t := secrets.token_hex(8)); self.reply(200, t)
        else: self.reply(400)
    def do_GET(self):
        token = self.headers.get("X-aws-ec2-metadata-token")
        if REQUIRE_TOKEN and token not in TOKENS: self.reply(401)
        elif self.path == ROLE: self.reply(200, '{"AccessKeyId": "FAKE", "Token": "FAKE"}')
        else: self.reply(404)
    def log_message(self, *args): pass

server = HTTPServer(("127.0.0.1", 0), FakeMetadata)
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_port}"

def preview(url):
    """The vulnerable feature: the SERVER fetches whatever URL a user sends."""
    try: return urllib.request.urlopen(url, timeout=2).read().decode()
    except urllib.error.HTTPError as e: return f"HTTP {e.code}"

print("IMDSv1 + SSRF:", preview(BASE + ROLE))
REQUIRE_TOKEN = True
print("IMDSv2 + SSRF:", preview(BASE + ROLE))

put = urllib.request.Request(BASE + "/latest/api/token", method="PUT",
                             headers={"X-aws-ec2-metadata-token-ttl-seconds": "60"})
token = urllib.request.urlopen(put).read().decode()
get = urllib.request.Request(BASE + ROLE, headers={"X-aws-ec2-metadata-token": token})
print("IMDSv2, real app:", urllib.request.urlopen(get).read().decode())
