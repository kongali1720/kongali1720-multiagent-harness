# Contributing to KONGALI1720 Multi-Agent Harness

Thanks for your interest in contributing. This project is built in the open and welcomes developers, security engineers, researchers, and anyone who wants to improve multi-agent engineering.

## Quick setup

```bash
git clone https://github.com/kongali1720/kongali1720-multiagent-harness.git
cd kongali1720-multiagent-harness
python -m unittest discover -s tests -v
```

You should see 41 tests pass. If not, open an issue with the full output.

## How to contribute

1. Pick an issue — look for good first issue or help wanted labels.
2. Comment on the issue — say you are working on it so nobody duplicates effort.
3. Fork and branch — create a branch like feat/short-description or fix/short-description.
4. Write code + tests — every new behavior needs a test.
5. Run the suite — python -m unittest discover -s tests -v must stay green.
6. Open a pull request — fill in the PR template and link the issue.

## What we look for

- Focused changes — one concern per PR.
- Tests for new behavior and regressions.
- Documentation updates when interfaces change.
- Backward compatibility where practical.
- Clear evidence in the PR description: what changed, why, how it was tested.

## Code style

- Python 3.11+, standard library only for the core harness.
- Follow existing patterns in src/engine.py, src/guardrails.py, src/worktrees.py.
- Keep functions small and testable.
- No third-party runtime dependencies unless discussed in an issue first.

## Security

If you find a vulnerability, do not open a public issue. See SECURITY.md.

## Questions

Open a discussion or an issue. We prefer honest questions over silent confusion.
