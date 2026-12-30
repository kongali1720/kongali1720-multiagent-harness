<!-- KONGALI1720 HERO BANNER -->
<p align="center">
  <img
    src="assets/branding/kongali1720-future-ai-agent-platform.png"
    width="100%"
    alt="KONGALI1720 Future AI Agent Platform"
  >
</p><p align="center"><img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%" alt="KONGALI1720 Official Header"></p>
<p align="center"><img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Banner"></p>
<p align="center"><a href="https://github.com/kongali1720/kongali1720-multiagent-harness/actions/workflows/ci.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="CI Status"></a><img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"><img src="https://img.shields.io/badge/Architecture-Multi--Agent%20Harness-111827?style=for-the-badge&logo=openai&logoColor=00E5FF" alt="Multi-Agent Harness"><img src="https://img.shields.io/badge/Guardrails-Policy%20Enforced-10B981?style=for-the-badge&logo=shield&logoColor=white" alt="Guardrails"><img src="https://img.shields.io/badge/Audit-JSONL%20Trace-F59E0B?style=for-the-badge&logo=databricks&logoColor=white" alt="Audit Trace"></p>

# kongali1720-multiagent-harness

Modular coding and multi-agent harness with strict tool contracts, pre-execution guardrails, scoped worktree handoffs, and auditable state transitions.

```mermaid
flowchart LR
    CLI["CLI Runner"] --> PL["Planner"] --> EX["Executor"] --> RV["Reviewer"]
    EX --> GR["Guardrails"]
    GR -->|Approved| WT["Git Worktree"]
    GR -->|Blocked / Gate| LOG["logs/*.jsonl"]
    EX --> LOG
    RV --> LOG
```

```mermaid
flowchart TD
    A([Start + trace_id]) --> B[Observe] --> C[Plan] --> D{Tool Call?}
    D -- No --> I[Persist Result] --> N([End])
    D -- Yes --> E[Guardrail Check]
    E -->|Blocked| G[Reject & Log] --> L[(JSONL Audit)]
    E -->|Gate| H[Approval Hold] --> L
    E -->|Allowed| J[Run in Worktree] --> K[Verify & Diff] --> L --> M{Max Steps?}
    M -- No --> B
    M -- Yes --> I
```

## Isolated Git Worktrees

Create a separate Git branch and working directory for an agent task:

```python
from src.worktrees import GitWorktreeManager

manager = GitWorktreeManager(repo_path=".")
task_path = manager.create("task-001", base_ref="HEAD")

print(f"Agent workspace: {task_path}")

# After reviewing and preserving any required changes:
manager.remove("task-001")
```

Each task receives its own `agent/<task_id>` branch. Worktrees are created
outside the source repository by default. Removal is non-forced: Git refuses
to remove a worktree with uncommitted changes. This module provides workspace
lifecycle management; it does not itself execute or sandbox agent tools.

## Quick Start
```bash
python -m unittest discover -s tests -v
python -m src.agent
```

---

## ☕ Support the Project

If this project has helped your research, learning, or security operations, consider supporting its continued development.

<p align="center"><a href="https://www.paypal.com/paypalme/bungtempong99"><img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000" alt="Support Development"></a></p>

Your support helps sustain development, improve documentation, maintain existing projects, build new tools, and dedicate more time to open-source work.

---

<p align="center">

### BUILD · SECURE · ANALYZE · INNOVATE

**Maintained by [KONGALI1720](https://github.com/kongali1720)**

*AppSec · FinTech · Web3 · Cybersecurity*

</p>
