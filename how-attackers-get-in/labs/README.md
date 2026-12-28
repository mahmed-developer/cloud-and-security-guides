# Labs

One small lab for each attack in the guide. All are optional. You need Python 3.8 or newer, and nothing else to install. Lab 5 also uses the `openssl` command, which most Linux and macOS systems already have.

The labs were tested on Linux. On Windows, use `py` instead of `python3`, and install OpenSSL or use WSL for Lab 5. Some results may look different.

The guide shows shortened output. Random values and speeds will differ on your computer.

| Lab | Run | What you see |
|---|---|---|
| 1 | `python3 01_email_triage.py` | The hidden evidence in a phishing email |
| 2 | `python3 02_file_triage.py` | How to inspect a file without opening it |
| 3 | `python3 03_jwt.py` | Why reading a token is not the same as verifying it |
| 4 | `python3 04_ports.py` | Which services other devices can reach |
| 5 | `python3 05_crypto.py` | Three common cryptography mistakes. Patterns that survive encryption (ECB), a plain hash used as a seal, and fast hashes for passwords |
| 6 | `python3 06_detect.py` | Simple rules that find attacks in logs |
| 7 | `python3 07_vulnerable_api.py` | A website that is broken on purpose |
| 8 | `python3 08_ssrf_metadata.py` | How a tricked server gives away cloud keys |

In Windows PowerShell, type `curl.exe` instead of `curl`.

For Lab 7, keep it running and open a second terminal:

    curl -H "X-User: alice" "127.0.0.1:8007/bad/invoice?id=1002"
    curl -H "X-User: alice" "127.0.0.1:8007/good/invoice?id=1002"
    curl -H "X-User: alice" "127.0.0.1:8007/bad/search?min=0%20OR%201=1"
    curl -H "X-User: alice" "127.0.0.1:8007/good/search?min=0%20OR%201=1"

To see the script injection, open this in a browser, then try it with `good`:

    http://127.0.0.1:8007/bad/hello?name=<script>alert(1)</script>

## Stay safe and legal

- Test only what you own or have written permission to test.
- Never put Lab 7 on a real server. It is broken on purpose.
- Lab 4 opens one port on your network for a moment while it runs.
- All keys, names and addresses are made up.
