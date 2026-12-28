"""Lab 1: triage a suspicious email without clicking anything.
Usage: python3 01_email_triage.py [message.eml]"""
import re, sys
from email import message_from_string
from email.utils import parseaddr

SAMPLE = """\
Return-Path: <bounce@mailer.example.net>
Authentication-Results: mx.yourcompany.example;
 spf=pass smtp.mailfrom=mailer.example.net;
 dkim=none;
 dmarc=fail header.from=northbank.example
From: Northbank Security <help@northbank.example>
Reply-To: help@northbank-alerts.example
Subject: Final notice: account closes in 30 minutes
Content-Type: text/html

<p>Dear customer,</p>
<a href="https://login.evil.example/s">https://northbank.example/login</a>
"""

raw = open(sys.argv[1]).read() if len(sys.argv) > 1 else SAMPLE
msg = message_from_string(raw)
domain = lambda header: parseaddr(msg.get(header, ""))[1].rpartition("@")[2].lower()

print("From        ", domain("From"))
print("Return-Path ", domain("Return-Path"))
print("Reply-To    ", domain("Reply-To"))

# Only trust the Authentication-Results header added by YOUR mail server.
results = msg.get("Authentication-Results", "")
for check in ("spf", "dkim", "dmarc"):
    found = re.search(rf"\b{check}=(\w+)", results)
    print(f"{check:<12} {found.group(1) if found else 'missing'}")

part = next((p for p in msg.walk() if p.get_content_type() == "text/html"), msg)
body = (part.get_payload(decode=True) or b"").decode(errors="replace")
for href, text in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', body, re.S):
    real = re.sub(r"^https?://([^/]+).*", r"\1", href, flags=re.S)
    shown = re.search(r"https?://([^/<\s]+)", text)
    if shown and shown.group(1) != real:
        print(f"LINK LIES    shows {shown.group(1)}, goes to {real}")
