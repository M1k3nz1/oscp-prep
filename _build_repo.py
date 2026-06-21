#!/usr/bin/env python3
"""Build structured OSCP repo from consolidated source files."""
from pathlib import Path

ROOT = Path(__file__).parent
CHECKLIST_SRC = Path(r"C:\Users\Ethan\.cursor\projects\c-prm-projects-oscp\agent-tools\8421a299-7d39-4572-85ca-e7ab82dba7db.txt")
CHEATSHEET_SRC = Path(r"C:\Users\Ethan\.cursor\projects\c-prm-projects-oscp\agent-tools\4bb12557-fa57-42be-bd1d-9f7c7538c1bb.txt")

# --- Checklists ---

def write_checklists():
    text = CHECKLIST_SRC.read_text(encoding="utf-8")
    # Commands section (before General Checklists)
    cmd_start = text.find("## Commands Cheat Sheet")
    gen_start = text.find("## General Checklists")
    commands = text[cmd_start:gen_start].strip()
    commands = commands.replace("## Commands Cheat Sheet", "# Quick Command Reference\n\n> From [crtvrffnrt/OSCP-Checklist-Cheatsheet2024](https://github.com/crtvrffnrt/OSCP-Checklist-Cheatsheet2024)\n\n[Back to checklists](../checklists/README.md)")

    sections = {
        "general.md": ("## General Checklists", "## Detailed Checklists"),
        "web-application.md": ("### Web Application Pre-Authentication Checklist", "### Web Application Directory Enumeration Checklist"),
        "web-directory-login.md": ("### Web Application Directory Enumeration Checklist", "### Web Application Login Checklist"),
        "web-exploits.md": ("### Web Application Login Checklist", "### Finding Vulnerabilities and Exploits Checklist"),
        "network-discovery.md": ("### Finding Vulnerabilities and Exploits Checklist", "### Network Discovery and Port Scan Checklist"),
        "network-scanning.md": ("### Network Discovery and Port Scan Checklist", "### Active Directory General Checklist"),
        "active-directory.md": ("### Active Directory General Checklist", "### Privilege Escalation Windows Checklist"),
        "privesc-windows.md": ("### Privilege Escalation Windows Checklist", "### Privilege Escalation Linux Checklist"),
        "privesc-linux.md": ("### Privilege Escalation Linux Checklist", "### Ligolo-ng Checklist"),
        "ligolo-ng.md": ("### Ligolo-ng Checklist", "**Remember:"),
    }

    (ROOT / "reference" / "quick-commands.md").write_text(commands + "\n", encoding="utf-8")

    for filename, (start_marker, end_marker) in sections.items():
        start = text.find(start_marker)
        end = text.find(end_marker, start + 1) if end_marker else len(text)
        if start == -1:
            continue
        body = text[start:end].strip()
        # Promote ### to ## for file-level headings
        lines = []
        for line in body.splitlines():
            if line.startswith("### "):
                lines.append("## " + line[4:])
            elif line.startswith("## General Checklists"):
                lines.append("# General Exam Checklists")
            else:
                lines.append(line)
        header = f"[Back to checklists](README.md)\n\n"
        (ROOT / "checklists" / filename).write_text(header + "\n".join(lines) + "\n", encoding="utf-8")

    # Merge web checklists into one file for cleaner nav
    web_parts = []
    for f in ["web-application.md", "web-directory-login.md", "web-exploits.md"]:
        p = ROOT / "checklists" / f
        if p.exists():
            web_parts.append(p.read_text(encoding="utf-8").replace("[Back to checklists](README.md)\n\n", ""))
            p.unlink()
    web_content = "# Web Application Checklists\n\n[Back to checklists](README.md)\n\n" + "\n\n---\n\n".join(web_parts)
    (ROOT / "checklists" / "web.md").write_text(web_content, encoding="utf-8")

    net_parts = []
    for f in ["network-discovery.md", "network-scanning.md"]:
        p = ROOT / "checklists" / f
        if p.exists():
            net_parts.append(p.read_text(encoding="utf-8").replace("[Back to checklists](README.md)\n\n", ""))
            p.unlink()
    net_content = "# Network Discovery & Scanning\n\n[Back to checklists](README.md)\n\n" + "\n\n---\n\n".join(net_parts)
    (ROOT / "checklists" / "network.md").write_text(net_content, encoding="utf-8")


def split_cheatsheet():
    text = CHEATSHEET_SRC.read_text(encoding="utf-8")
    # Remove intro boilerplate up to first # General
    intro_end = text.find("# General")
    text = text[intro_end:]

    splits = [
        ("01-general.md", "# General", "# Recon and Enumeration"),
        ("02-recon-enumeration.md", "# Recon and Enumeration", "# Web Attacks"),
        ("03-web-attacks.md", "# Web Attacks", "# Exploitation"),
        ("04-exploitation.md", "# Exploitation", "# Windows Privilege Escalation"),
        ("05-windows-privesc.md", "# Windows Privilege Escalation", "# Linux Privilege Escalation"),
        ("06-linux-privesc.md", "# Linux Privilege Escalation", "# Post Exploitation"),
        ("07-post-exploitation.md", "# Post Exploitation", "# Active Directory Pentesting"),
        ("08-active-directory.md", "# Active Directory Pentesting", None),
    ]

    for filename, start_marker, end_marker in splits:
        start = text.find(start_marker)
        if start == -1:
            continue
        end = text.find(end_marker, start + 1) if end_marker else len(text)
        body = text[start:end].strip()
        title_map = {
            "01-general.md": "General & Transfers",
            "02-recon-enumeration.md": "Recon & Enumeration",
            "03-web-attacks.md": "Web Attacks",
            "04-exploitation.md": "Exploitation",
            "05-windows-privesc.md": "Windows Privilege Escalation",
            "06-linux-privesc.md": "Linux Privilege Escalation",
            "07-post-exploitation.md": "Post Exploitation",
            "08-active-directory.md": "Active Directory",
        }
        header = (
            f"# {title_map[filename]}\n\n"
            f"> Consolidated from [saisathvik1/OSCP-Cheatsheet](https://github.com/saisathvik1/OSCP-Cheatsheet)\n\n"
            f"[Back to cheatsheets](README.md)\n\n---\n\n"
        )
        # Replace first heading since we add our own
        lines = body.splitlines()
        if lines and lines[0].startswith("# "):
            lines = lines[1:]
        content = header + "\n".join(lines).strip() + "\n"
        (ROOT / "cheatsheets" / filename).write_text(content, encoding="utf-8")


def write_readmes():
    (ROOT / "checklists" / "README.md").write_text("""# OSCP Exam Checklists

Step-by-step checklists for PEN-200 / OSCP+ exam methodology. Sourced from [crtvrffnrt/OSCP-Checklist-Cheatsheet2024](https://github.com/crtvrffnrt/OSCP-Checklist-Cheatsheet2024).

> **Enumeration is the key.** If you get stuck, step back, review your steps, and try harder.

## Checklists

| Phase | File |
|-------|------|
| Before you start | [general.md](general.md) |
| Network discovery | [network.md](network.md) |
| Web applications | [web.md](web.md) |
| Active Directory | [active-directory.md](active-directory.md) |
| Windows privesc | [privesc-windows.md](privesc-windows.md) |
| Linux privesc | [privesc-linux.md](privesc-linux.md) |
| Pivoting (Ligolo-ng) | [ligolo-ng.md](ligolo-ng.md) |

## Quick commands

Essential one-liners: [../reference/quick-commands.md](../reference/quick-commands.md)
""", encoding="utf-8")

    (ROOT / "cheatsheets" / "README.md").write_text("""# OSCP Command Cheatsheets

Practical commands organized by attack phase. Consolidated from [saisathvik1/OSCP-Cheatsheet](https://github.com/saisathvik1/OSCP-Cheatsheet).

## Cheatsheets

| # | Topic | File |
|---|-------|------|
| 1 | General, transfers, cracking | [01-general.md](01-general.md) |
| 2 | Recon & service enumeration | [02-recon-enumeration.md](02-recon-enumeration.md) |
| 3 | Web attacks (LFI, SQLi, etc.) | [03-web-attacks.md](03-web-attacks.md) |
| 4 | Exploitation & shells | [04-exploitation.md](04-exploitation.md) |
| 5 | Windows privilege escalation | [05-windows-privesc.md](05-windows-privesc.md) |
| 6 | Linux privilege escalation | [06-linux-privesc.md](06-linux-privesc.md) |
| 7 | Post exploitation | [07-post-exploitation.md](07-post-exploitation.md) |
| 8 | Active Directory | [08-active-directory.md](08-active-directory.md) |
""", encoding="utf-8")


if __name__ == "__main__":
    write_checklists()
    split_cheatsheet()
    write_readmes()
    print("Done.")
