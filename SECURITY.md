# Security Policy

## Supported versions

| Version | Supported |
|---------|-----------|
| 1.x     | Yes       |

## Reporting a vulnerability

If you find a security vulnerability in KONGALI1720 Multi-Agent Harness, please do not open a public issue.

Instead, email kongali1720@gmail.com with:

- A description of the vulnerability.
- Steps to reproduce.
- Potential impact.
- Any suggested fix.

You should receive a response within 72 hours.

## What counts as a vulnerability

- Guardrail bypass (path traversal, command injection, permission escape).
- Worktree isolation failure (writing outside the isolated worktree).
- Audit log tampering or missing events.
- Provider adapter issues that leak credentials or allow SSRF.
- Any code execution outside the intended tool boundary.

## Disclosure policy

We follow coordinated disclosure. Once a fix is released, we will credit the reporter unless they prefer to remain anonymous.
