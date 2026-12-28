# How Attackers Get In

**A beginner's guide to cyber and cloud security.** Real attacks, explained step by step, for everyday users, students, developers, testers and DevOps engineers.

[**Read the guide (PDF, 68 pages)**](How-Attackers-Get-In.pdf)

<p>
  <a href="How-Attackers-Get-In.pdf"><img src="images/cover.png" width="32%" alt="Cover of the guide"></a>
  <img src="images/safe-cloud-setup.png" width="32%" alt="Diagram of a private app and database behind a load balancer and a bastion">
  <img src="images/routes.png" width="32%" alt="A table of routes into security for students, developers, DevOps and others">
</p>

News about hacking usually stops at "they were hacked". This guide shows what happened in between. The aim is that, by the end, you can read about an attack and think it through with four questions:

1. How did they get in?
2. What let them go further?
3. What would have stopped it?
4. What should I do about it?

Part 4 gives you an attack you haven't seen, so you can try the questions yourself.

## Read only what you need

| If you are | Read |
|---|---|
| Not technical, and want to be safe | Part 1 |
| Just curious | The real case in Part 1, the first page of each attack, then the exercise in Part 4 |
| A student, or new to IT | All of it, in order |
| Looking for a first job | Parts 1 to 4, then Part 6 |
| A developer | Part 1, Attacks 3, 5, 7 and 8, then Part 5 |
| A tester or QA engineer | The habits and basics, Attacks 3, 7 and 8, then the pages on code flaws and testing |
| In DevOps or IT | Part 1, Attacks 3, 4, 6, 7 and 8, then Part 5 |
| An architect | Attacks 3, 4 and 8, then the cloud, pipeline, AI agent, standards and recovery pages |

Page 4 of the guide has the exact pages, as links.

## What's inside

**Part 1. Stay safe.** A real phishing case with the names left out, everyday habits, where to find the settings, common scams, and what to do when something goes wrong.

**Part 2. The basics.** The words you need, what happens when you open a website, and what happens inside a computer.

**Part 3. Eight real attacks.**

| | Story | Attack | What it teaches |
|---|---|---|---|
| 1 | They asked to be let in | Marks & Spencer, 2025 | Social engineering |
| 2 | The alarm two days early | British Library, 2023 | Malware and ransomware |
| 3 | One page without a second check | Change Healthcare, 2024 | Identity and access |
| 4 | Inside the phone companies | Salt Typhoon, 2024 | Secure networks |
| 5 | The stolen master key | Microsoft's stolen signing key, 2023 | Cryptography and certificates |
| 6 | Infected before you open the box | BADBOX 2.0, 2025 | Devices and detection |
| 7 | The flaw with no fix | MOVEit, 2023 | Data and applications |
| 8 | Old passwords that still worked | Snowflake customers, 2024 | Cloud security |

The first page of each attack. Click one to read it:

<p>
  <img src="images/attack-1-marks-and-spencer.png" width="24%" alt="Attack 1, Marks & Spencer: each step, what the attackers did and what could have stopped it">
  <img src="images/attack-2-british-library.png" width="24%" alt="Attack 2, British Library: each step, what the attackers did and what could have stopped it">
  <img src="images/attack-3-change-healthcare.png" width="24%" alt="Attack 3, Change Healthcare: each step, what the attackers did and what could have stopped it">
  <img src="images/attack-4-salt-typhoon.png" width="24%" alt="Attack 4, Salt Typhoon: each step, what the attackers did and what could have stopped it">
  <img src="images/attack-5-microsoft-key.png" width="24%" alt="Attack 5, Microsoft's stolen signing key: each step, what the attackers did and what could have stopped it">
  <img src="images/attack-6-badbox.png" width="24%" alt="Attack 6, BADBOX 2.0: each step, what the attackers did and what could have stopped it">
  <img src="images/attack-7-moveit.png" width="24%" alt="Attack 7, MOVEit: each step, what the attackers did and what could have stopped it">
  <img src="images/attack-8-snowflake.png" width="24%" alt="Attack 8, Snowflake customers: each step, what the attackers did and what could have stopped it">
</p>

**Part 4. Solve one yourself.** Two invented attacks, with the answers.

**Part 5. Build it safely.** Cloud networks, a safe basic setup, servers, code flaws beside their fixes, one security test from start to finish, sign-in, secrets, a pipeline that scans the code, AI agents, standards and recovery.

**Part 6. Where to go next.** Security roles, a route for each starting point, a first home lab, first-job advice and a 30-day plan.

## The labs

Eight short Python scripts in [`labs`](labs) let you see the ideas work. You can skip all of them, because the guide shows the main result of each one. They need no extra Python packages, and are made to run on your own computer.

## The pipeline example

[`examples/secure-pipeline.yml`](examples/secure-pipeline.yml) is the full version of the pipeline in Part 5. The scan steps were run on a small Node.js sample app. The image scan passed after npm was removed from the image, as the comment in the file explains. The deploy job was not run, so adapt and test it before you rely on it.

## How it was made

This guide is based on my notes and experience, and was made with the help of AI. The sources are listed at the back so you can check the claims.

## Found a mistake?

Please [open an issue](https://github.com/mahmed-developer/cloud-and-security-guides/issues) with the page number and what should change.

## License

© 2026 M Ahmed.

- **Guide, text and images:** [CC BY 4.0](../LICENSE). You may share, translate and adapt them, also commercially, if you give credit, link to the license and say what you changed.
- **Code in `labs` and `examples`:** [MIT](../LICENSE-CODE).
- **Fonts and icons** keep their own licenses: Bricolage Grotesque, Atkinson Hyperlegible and IBM Plex Mono (SIL Open Font License 1.1), and Lucide (ISC).

Suggested credit: *How Attackers Get In* by M Ahmed, CC BY 4.0.

---

By M Ahmed

[More guides](../README.md)
