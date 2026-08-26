<p align="center">
  <img src="https://img.shields.io/badge/Python-3.6+-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT--CC-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/CVE--2026--63030-red?style=for-the-badge" />
  <img src="https://img.shields.io/badge/CVE--2026--60137-red?style=for-the-badge" />
</p>

<p align="center">
  <b>WPS<span style="color:#ff4444">CC</span></b> — WordPress Scanner & exploitation Chain Creator<br/>
  <i>Pre-auth RCE PoC for CVE-2026-63030 + CVE-2026-60137</i>
</p>

---

## About

**WpScc** is a single-file Python tool for authorized WordPress security testing. It chains two core vulnerabilities in WordPress core to achieve unauthenticated Remote Code Execution (RCE) without password cracking or credential theft.

| Vulnerability | Affects | Fixed In |
|---|---|---|
| **CVE-2026-63030** — REST Batch Route Confusion | WordPress 6.9.0–6.9.4, 7.0.0–7.0.1 | 6.9.5 / 7.0.2 |
| **CVE-2026-60137** — `author__not_in` SQL Injection | WordPress 6.8.x (with plugin/theme forwarding) | Patch varies |

**Original discovery:** Adam Kues — Searchlight Cyber

---

## Features

- **8 operation modes** — scan, check, dump, read, sqli, shell, rce, root-prereq
- **Pre-Auth RCE** — full chain from unauthenticated to webshell, zero credentials needed
- **Post-Auth RCE** — admin login → plugin upload → command execution
- **Direct SQLi** — `author__not_in` blind injection via facilitating endpoint (CVE-2026-60137)
- **Content-based & Time-based blind SQLi** — char-by-char data extraction
- **UNION-based SQLi** — direct query execution when columns align
- **Admin auto-creation** — Customizer changeset poisoning + oEmbed cache exploit
- **Custom headers** (`-H`) — Bearer auth, IP spoofing, session cookies
- **Proxy support** — route through Burp/ZAP for analysis
- **Mass scanning** — multi-threaded host scanning with JSON output
- **Zero dependencies** — Python 3.6+ stdlib only, no pip install required

---

## Quick Start

```bash
# Clone
git clone https://github.com/ka01nq/wpscc.git
cd wpscc

# Confirm SQLi (non-destructive)
python3 WpSecc.py --check http://target

# Pre-auth RCE (no password needed)
python3 WpSecc.py --rce http://target --cmd id

# Direct SQLi (CVE-2026-60137)
python3 WpSecc.py --sqli http://target \
  --endpoint "/?page=1" --param "author_not_in" \
  --true-contains "Welcome"

# With custom headers
python3 WpSecc.py --rce http://target \
  -H "Authorization: Bearer token" \
  -H "X-Forwarded-For: 127.0.0.1" \
  --cmd id
```

---

## Modes

| Flag | Mode | Description |
|------|------|-------------|
| `--scan` | Scanner | Fingerprint + detect batch route confusion exposure |
| `--check` | Confirm | Verify blind SQLi (content + time oracle) |
| `--dump` | Extract | Dump data via content-based blind SQLi |
| `--read` | Extract | Extract data via time-based blind SQLi |
| `--sqli` | SQLi | Direct `author__not_in` blind SQLi (CVE-2026-60137) |
| `--shell` | RCE | Post-auth RCE via admin plugin upload |
| `--rce` | RCE | Pre-auth RCE — full chain, no credentials |
| `--root-prereq` | Check | Diagnose root privilege escalation paths |

---

## Lab Setup

```bash
git clone https://github.com/0xsha/wp2shell /tmp/lab
cd /tmp/lab/lab

# Main lab (WP 6.9.4, port 8080)
docker compose up -d

# SQLi-only lab (WP 6.8.3, port 8082)
docker compose -f docker-compose.sqli.yml up -d

# Check readiness
docker compose logs -f wpcli
# Wait for "LAB READY"
```

**Default credentials:** `admin` / `Admin!2345`

---

## License

[MIT License + Commons Clause](LICENSE)

This project is free for personal and authorized security testing use.
Commercial use and hosting as a managed service requires a separate license.
