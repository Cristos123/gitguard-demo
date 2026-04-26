# GitGuard Demo — Vulnerable Project

> ⚠️ **This repository is intentionally vulnerable.**
> It exists to demonstrate [GitGuard](https://github.com/yourusername/gitguard)
> security scanning capabilities. **Do not use any credentials here in production.**

## What's Inside

This project simulates a real-world codebase that a developer
accidentally left with security vulnerabilities:

| File | Vulnerabilities |
|------|----------------|
| `config.py` | Hardcoded AWS keys, DB password, API keys |
| `scripts/setup.sh` | Reverse shell, data exfiltration, curl pipe to bash |
| `scripts/deploy.sh` | Privilege escalation, chmod 777, sudo abuse |
| `app/main.py` | Obfuscated malicious code |
| `.github/workflows/deploy.yml` | Suspicious CI/CD pipeline |
| `certs/production.key` | Exposed private key |

## How to Scan It

```bash
# Using GitGuard (this is what catches these issues)
python3 git_guard_ai.py scan https://github.com/YOUR_USERNAME/gitguard-demo

# Or with the command
gitguard-ai scan https://github.com/YOUR_USERNAME/gitguard-demo
```

## About GitGuard

GitGuard scans GitHub repositories for security threats BEFORE
you clone them. Built with Python + Groq AI.

All secrets in this repo are fake and for demonstration only.
