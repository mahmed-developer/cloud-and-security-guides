"""Lab 6: write two detections and run them over sample logs."""
import re
from collections import defaultdict

AUTH_LOG = [f"sshd[811]: Failed password for root from 203.0.113.9 port {p} ssh2"
            for p in range(40000, 40012)]
AUTH_LOG += [f"sshd[812]: Failed password for {u} from 198.51.100.7 port 5000{i} ssh2"
             for i, u in enumerate(["amna", "bilal", "chen", "dana", "eli", "farah"])]
AUTH_LOG += ["sshd[813]: Failed password for sara from 192.0.2.44 port 51000 ssh2",
             "sshd[814]: Accepted password for sara from 192.0.2.44 port 51001 ssh2",
             "sshd[815]: Accepted password for eli from 198.51.100.7 port 50010 ssh2"]

PROCESSES = [   # parent, child, command line (Sysmon event 1 has these fields)
    ("explorer.exe", "winword.exe", "WINWORD.EXE report.docx"),
    ("winword.exe", "powershell.exe", "powershell -w hidden -enc SQBFAFgA..."),
    ("code.exe", "powershell.exe", "powershell ./build.ps1"),
]

fails, wins = defaultdict(list), defaultdict(set)
for line in AUTH_LOG:
    if m := re.search(r"(Failed|Accepted) password for (?:invalid user )?(\S+) from (\S+)", line):
        outcome, user, ip = m.groups()
        fails[ip].append(user) if outcome == "Failed" else wins[ip].add(user)

for ip, users in fails.items():
    if len(users) >= 10 and len(set(users)) == 1:
        kind = "brute force"
    elif len(set(users)) >= 5:
        kind = "password spraying"
    else:
        continue                                   # one typo is not an attack
    print(f"[medium] {kind} from {ip}: {len(users)} failures, {len(set(users))} user(s)")
    for user in wins[ip]:
        print(f"[HIGH]   {ip} then logged in as {user}")

OFFICE = {"winword.exe", "excel.exe", "powerpnt.exe", "outlook.exe"}
SHELLS = {"powershell.exe", "pwsh.exe", "cmd.exe", "wscript.exe", "mshta.exe"}
for parent, child, cmd in PROCESSES:
    if parent in OFFICE and child in SHELLS:
        print(f"[HIGH]   {parent} started {child}: {cmd}")
