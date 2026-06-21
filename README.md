<p align="center">
  <img width="200" height="200" src="images/kali-linux.svg" alt="Kali Linux">
</p>

# OSCP Study Repository

A consolidated, well-structured OSCP / PEN-200 / OSCP+ reference combining methodology checklists, command cheatsheets, payloads, and curated exploits from three community resources.

> **Try harder.** Enumeration wins exams.

---

## Repository Structure

```
oscp/
├── checklists/          # Step-by-step exam methodology (what to do, in order)
├── cheatsheets/         # Commands by attack phase (how to do it)
├── reference/           # Quick commands, exam notes, external links
├── exploits/            # Curated PoCs for common OSCP-relevant CVEs
└── resources/           # Shells, scripts, and helper files
```

---

## Quick Start — Exam Workflow

| Step | Action | Go to |
|------|--------|-------|
| 1 | Host discovery & port scan | [Network checklist](checklists/network.md) |
| 2 | Service enumeration | [Recon cheatsheet](cheatsheets/02-recon-enumeration.md) |
| 3 | Web / app testing | [Web checklist](checklists/web.md) · [Web cheatsheet](cheatsheets/03-web-attacks.md) |
| 4 | Exploit & get shell | [Exploitation cheatsheet](cheatsheets/04-exploitation.md) |
| 5 | Privilege escalation | [Windows](checklists/privesc-windows.md) · [Linux](checklists/privesc-linux.md) |
| 6 | AD / lateral movement | [AD checklist](checklists/active-directory.md) · [AD cheatsheet](cheatsheets/08-active-directory.md) |
| 7 | Pivot to internal networks | [Ligolo-ng](checklists/ligolo-ng.md) |

Before anything else, read the [general exam checklist](checklists/general.md).

---

## Documentation

### Checklists (Methodology)

Structured *what to check* lists for OSCP+ — ideal during labs and the exam.

- [Overview](checklists/README.md)
- [General / Before Starting](checklists/general.md)
- [Network Discovery & Scanning](checklists/network.md)
- [Web Applications](checklists/web.md)
- [Active Directory](checklists/active-directory.md)
- [Windows Privilege Escalation](checklists/privesc-windows.md)
- [Linux Privilege Escalation](checklists/privesc-linux.md)
- [Ligolo-ng Pivoting](checklists/ligolo-ng.md)

### Cheatsheets (Commands)

Copy-paste commands organized by phase.

- [Overview](cheatsheets/README.md)
- [01 — General & Transfers](cheatsheets/01-general.md)
- [02 — Recon & Enumeration](cheatsheets/02-recon-enumeration.md)
- [03 — Web Attacks](cheatsheets/03-web-attacks.md)
- [04 — Exploitation & Shells](cheatsheets/04-exploitation.md)
- [05 — Windows Privesc](cheatsheets/05-windows-privesc.md)
- [06 — Linux Privesc](cheatsheets/06-linux-privesc.md)
- [07 — Post Exploitation](cheatsheets/07-post-exploitation.md)
- [08 — Active Directory](cheatsheets/08-active-directory.md)

### Reference

- [Quick command reference](reference/quick-commands.md) — TTY upgrade, PowerShell, Mimikatz one-liners
- [Exam notes & restrictions](reference/exam-notes.md) — tool policy, reporting, external resources
- [Exploits index](reference/exploits-index.md) — CVE PoCs in `exploits/`

### Payloads & Scripts

| Path | Contents |
|------|----------|
| [resources/](resources/) | PHP reverse shell, powercat, PowerView, PowerUp, PrivescCheck, etc. |
| [exploits/](exploits/) | EternalBlue, Dirty COW, PwnKit, Drupal, WordPress, and more |

---

## External Resources

| Resource | Link |
|----------|------|
| HackTricks | [book.hacktricks.xyz](https://book.hacktricks.xyz/) |
| The Hacker Recipes | [thehacker.recipes](https://www.thehacker.recipes/) |
| OSCP Exam Guide | [OffSec Help Center](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) |
| 0xsyr0 Full Cheat Sheet | [github.com/0xsyr0/OSCP](https://github.com/0xsyr0/OSCP) |
| AD Mindmap | [Orange Cyberdefense](https://orange-cyberdefense.github.io/ocd-mindmaps/) |

---

## Sources & Attribution

This repo merges and reorganizes content from:

- [crtvrffnrt/OSCP-Checklist-Cheatsheet2024](https://github.com/crtvrffnrt/OSCP-Checklist-Cheatsheet2024) — exam checklists
- [saisathvik1/OSCP-Cheatsheet](https://github.com/saisathvik1/OSCP-Cheatsheet) — command reference
- [0xsyr0/OSCP](https://github.com/0xsyr0/OSCP) — exploits, resources, extended reference

See [ATTRIBUTIONS.md](ATTRIBUTIONS.md) for full credits.

---

## Disclaimer

Use this material only on systems you are authorized to test (labs, exam environment, CTFs). Verify current [OSCP exam tool restrictions](reference/exam-notes.md) before the exam — some automated tools (e.g. `sqlmap`, LinPEAS auto-exploit) may be prohibited.
