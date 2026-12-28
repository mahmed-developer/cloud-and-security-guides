"""Lab 7: three web flaws beside their fixes. Listens on 127.0.0.1 only.
Never deploy this. It is broken on purpose."""
import html, sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE invoices (id INTEGER, owner TEXT, total INTEGER)")
db.executemany("INSERT INTO invoices VALUES (?,?,?)",
               [(1001, "alice", 40), (1002, "bob", 9000)])

class API(BaseHTTPRequestHandler):
    def reply(self, code, body, kind="text/plain"):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write((body + "\n").encode())

    def do_GET(self):
        url = urlparse(self.path)
        arg = {k: v[0] for k, v in parse_qs(url.query).items()}
        user = self.headers.get("X-User", "")   # stands in for a real session
        try:
            self.route(url.path, arg, user)
        except (KeyError, sqlite3.Error) as e:
            self.reply(400, f"bad request: {type(e).__name__}")

    def route(self, path, arg, user):
        if path == "/bad/invoice":              # IDOR: never asks whose it is
            row = db.execute("SELECT * FROM invoices WHERE id=?", (arg["id"],)).fetchone()
            self.reply(200, str(row))
        elif path == "/good/invoice":           # ownership is part of the query
            row = db.execute("SELECT * FROM invoices WHERE id=? AND owner=?",
                             (arg["id"], user)).fetchone()
            self.reply(200, str(row)) if row else self.reply(404, "not found")
        elif path == "/bad/search":             # SQL injection
            sql = f"SELECT * FROM invoices WHERE owner='{user}' AND total > {arg['min']}"
            self.reply(200, str(db.execute(sql).fetchall()))
        elif path == "/good/search":            # parameters stay values
            sql = "SELECT * FROM invoices WHERE owner=? AND total > ?"
            self.reply(200, str(db.execute(sql, (user, int_or_zero(arg["min"]))).fetchall()))
        elif path == "/bad/hello":              # reflected XSS
            self.reply(200, f"<h1>Hi {arg['name']}</h1>", "text/html")
        elif path == "/good/hello":             # encoded for HTML
            self.reply(200, f"<h1>Hi {html.escape(arg['name'])}</h1>", "text/html")
        else:
            self.reply(404, "not found")

    def log_message(self, *args): pass

def int_or_zero(text):
    try: return int(text)
    except ValueError: return 0

if __name__ == "__main__":
    print("Broken on purpose, on http://127.0.0.1:8007  (Ctrl+C to stop)", flush=True)
    try:
        HTTPServer(("127.0.0.1", 8007), API).serve_forever()
    except OSError:
        print("Port 8007 is already in use. Is the lab running in another window?")
    except KeyboardInterrupt:
        pass
