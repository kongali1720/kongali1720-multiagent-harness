# KONGALI1720 Multi-Agent Harness

**Let AI modify your code in an isolated Git worktree - with audit logs, guardrails, and tests. If it breaks, your main repo is untouched.**

An open-source engineering foundation for running multi-agent coding tasks safely: Planner -> Executor -> Reviewer, each step governed, isolated, and auditable.

---

## Quickstart (2 minutes)

```bash
git clone https://github.com/kongali1720/kongali1720-multiagent-harness.git
cd kongali1720-multiagent-harness
python -m unittest discover -s tests -v
```

You should see **41 tests pass** - including the end-to-end calculator workflow and the adversarial guardrail tests.

---

## Run the workflow

```bash
python scripts/run_workflow.py
```

This creates an isolated worktree, writes calculator.py and test_calculator.py, runs the test suite inside the worktree, records an audit log, and prints a summary. Your main working tree is not modified.

---

## Full architecture and roadmap

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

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

## 1. Project Vision

The future of AI will not be built by a single model acting alone.

It will be shaped by intelligent systems where specialized agents collaborate, challenge assumptions, execute tasks, review outcomes, and continuously improve through measurable evidence.

**KONGALI1720 Multi-Agent Harness exists to make that future practical.**

We are building an open-source foundation where developers can orchestrate multiple AI agents through structured workflows, connect different model providers, govern tool execution, isolate engineering tasks, and evaluate results with transparency.

Our goal is not to create another AI chatbot.

Our goal is to give developers the engineering foundation to build reliable, extensible, and accountable multi-agent systems.

> We believe the next generation of software will be built by humans and collaborative AI systems.

## 2. Why This Project Exists

AI agents are becoming increasingly capable, but building dependable multi-agent systems remains an engineering challenge.

Developers need more than access to a model API. They need:

- Structured coordination between specialized agents.
- Reliable execution and independent review.
- Explicit permissions and controlled tool access.
- Isolated engineering workspaces.
- Transparent execution histories and audit evidence.
- Reproducible evaluations and benchmarks.
- Extensible interfaces for providers, agents, and tools.

KONGALI1720 Multi-Agent Harness is designed to bring these engineering capabilities together.

Our mission is to help developers move from experimental agent workflownstrations to structured, testable, maintainable, and accountable AI engineering systems.

## 3. The Five Engineering Challenges

| Challenge     | Engineering Objective                                                   |
| ------------- | ----------------------------------------------------------------------- |
| Coordination  | Coordinate specialized agents without losing task context or direction. |
| Reliability   | Verify agent outputs before accepting them.                             |
| Security      | Control tool access and execution boundaries.                           |
| Transparency  | Make decisions, activities, and outcomes auditable.                     |
| Extensibility | Allow developers to build their own agents, providers, and tools.       |

## 4. Engineering Principles

We build around five principles:

- **Open:** Developers should be able to inspect, extend, and adapt the system.
- **Modular:** Components should evolve independently without unnecessary architectural lock-in.
- **Secure by Design:** Tool access and execution must operate within explicit boundaries.
- **Measurable:** Agent performance should be evaluated through reproducible tests and evidence.
- **Human Accountable:** Automation should strengthen engineering decisions, not eliminate responsibility.

## 5. Target Architecture

The architecture is designed as a modular engineering stack.

```mermaid
flowchart TB
    DEV["Developer / Engineering Team"]
    CLI["Developer Interface<br/>CLI · Python API · SDK"]
    ORCH["Multi-Agent Orchestrator<br/>Task State · Coordination · Workflow"]
    
    subgraph AGENTS["Specialized Agent Layer"]
        PLAN["Planner<br/>Task Decomposition"]
        EXEC["Executor<br/>Task Execution"]
        REVIEW["Reviewer<br/>Independent Verification"]
    end

    subgraph GOVERNANCE["Governance & Execution Layer"]
        REG["Tool Registry"]
        SCHEMA["Argument Schema Validation"]
        PERM["Permissions & Guardrails"]
        WORK["Git Worktree Isolation"]
    end

    subgraph PROVIDERS["Model Provider Layer"]
        PROVIDER["Provider Adapters"]
        OPENAI["OpenAI-Compatible APIs"]
        OTHER["Additional Providers"]
    end

    subgraph EVIDENCE["Evidence & Evaluation Layer"]
        AUDIT["Structured Audit Logs"]
        TRACE["Execution Traces"]
        TEST["Tests & Benchmarks"]
        REPORT["Evaluation Reports"]
    end

    DEV --> CLI
    CLI --> ORCH
    ORCH --> PLAN
    PLAN --> EXEC
    EXEC --> REVIEW
    REVIEW --> ORCH

    EXEC --> REG
    REG --> SCHEMA
    SCHEMA --> PERM
    PERM --> WORK

    PLAN --> PROVIDER
    EXEC --> PROVIDER
    REVIEW --> PROVIDER
    PROVIDER --> OPENAI
    PROVIDER --> OTHER

    ORCH --> AUDIT
    EXEC --> TRACE
    REVIEW --> TEST
    AUDIT --> REPORT
    TRACE --> REPORT
    TEST --> REPORT
```

### Core Components

| Component         | Responsibility                                            |
| ----------------- | --------------------------------------------------------- |
| Planner           | Understand objectives and create structured task plans.   |
| Executor          | Execute approved tasks through registered tools.          |
| Reviewer          | Inspect execution outcomes and verify results.            |
| Orchestrator      | Coordinate agents, task states, and workflow transitions. |
| Tool Registry     | Register and manage available tools.                      |
| Schema Validation | Validate tool arguments against explicit contracts.       |
| Guardrails        | Enforce execution policies and approval requirements.     |
| Worktree Manager  | Isolate engineering tasks using Git worktrees.            |
| Provider Adapters | Connect the system to supported model providers.          |
| Audit Logger      | Record structured execution events and evidence.          |
| Evaluation Engine | Measure outcomes using reproducible tests and benchmarks. |

*This is the target architecture. Components are implemented incrementally; the diagram does not imply that every capability is already production-ready.*

## 6. End-to-End Multi-Agent Workflow

Our primary engineering objective is a real coding workflow, not a simulated chatbot interaction.

```mermaid
flowchart TD
    START([Developer submits coding task])
    PLAN["Planner analyzes objective"]
    TASK["Generate structured task plan"]
    CREATE["Create isolated Git worktree"]
    CHECK["Validate tool arguments and permissions"]
    DECIDE{"Execution allowed?"}
    APPROVAL["Request human approval"]
    BLOCK["Reject and record blocked action"]
    EXEC["Executor modifies project files"]
    TEST["Run tests and collect results"]
    REVIEW["Reviewer inspects code diff and test evidence"]
    ACCEPT{"Review accepted?"}
    REVISE["Return findings for correction"]
    AUDIT["Record audit events and execution trace"]
    REPORT["Generate execution report"]
    END([Task completed or safely rejected])

    START --> PLAN
    PLAN --> TASK
    TASK --> CREATE
    CREATE --> CHECK
    CHECK --> DECIDE
    DECIDE -->|Yes| EXEC
    DECIDE -->|Approval required| APPROVAL
    DECIDE -->|No| BLOCK
    APPROVAL -->|Approved| EXEC
    APPROVAL -->|Denied| BLOCK
    EXEC --> TEST
    TEST --> REVIEW
    REVIEW --> ACCEPT
    ACCEPT -->|Yes| AUDIT
    ACCEPT -->|No| REVISE
    REVISE --> CHECK
    BLOCK --> AUDIT
    AUDIT --> REPORT
    REPORT --> END
```

### Expected Workflownstration

A developer submits:

```text
Create a Python calculator module with unit tests.
Run the tests, review the changes, and produce an execution report.
```

The system should workflownstrate:

1. Planner creates an actionable task plan.
2. Executor works in an isolated Git worktree.
3. Tool governance validates and controls tool calls.
4. Source files are actually created or modified.
5. Tests execute and produce verifiable results.
6. Reviewer inspects the code changes and test evidence.
7. Audit logs capture the execution history.
8. An execution report presents the final outcome.

The workflownstration must be backed by real file changes, test results, review evidence, and audit records. Mock providers may be used for deterministic tests, but must not be misrepresented as real model-driven execution.

## 7. Engineering Pillars

| Pillar                    | Target Capabilities                              |
| ------------------------- | ------------------------------------------------ |
| Multi-Agent Orchestration | Planner, Executor, Reviewer, task coordination   |
| Model Independence        | Provider adapters, OpenAI-compatible integration |
| Tool Governance           | Registry, schemas, permissions, guardrails       |
| Execution Isolation       | Git worktree-based task workflows                |
| Auditability              | Structured logs, execution traces, evidence      |
| Evaluation                | Reproducible tests, benchmarks, reports          |
| Extensibility             | Agent SDK, Tool SDK, plugin interfaces           |
| Developer Experience      | CLI, Python API, documentation, examples         |

## 8. Development Roadmap

The roadmap defines the order in which the project will evolve. Each phase must produce working software and verifiable evidence.

```mermaid
flowchart TD
    P1["Phase 1<br/>Foundation & Repository Integrity"]
    P2["Phase 2<br/>Governed Tool Execution"]
    P3["Phase 3<br/>Real Multi-Agent Coding Workflow"]
    P4["Phase 4<br/>Model Provider Independence"]
    P5["Phase 5<br/>Audit & Observability"]
    P6["Phase 6<br/>Evaluation & Benchmarking"]
    P7["Phase 7<br/>Agent & Tool SDK"]
    P8["Phase 8<br/>Developer Adoption & Stable Release"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6 --> P7 --> P8
```

### Phase 1 — Foundation & Repository Integrity

**Objective:** Establish a dependable engineering foundation.

Deliverables:

- Repository structure and architecture documentation.
- Stable configuration and dependency management.
- Consistent interfaces and error handling.
- Reliable unit and integration tests.
- CI workflow and test reporting.
- Reproducible installation and quickstart.

Acceptance evidence:

- Clean installation.
- Test suite executes successfully.
- CI workflow completes successfully.
- Documentation matches actual implementation.

### Phase 2 — Governed Tool Execution

**Objective:** Make tool execution explicit, validated, and controlled.

Deliverables:

- Tool-specific argument schemas.
- Required and optional argument validation.
- Strict type and enum validation.
- Nested object and array validation.
- Rejection of unknown arguments.
- Permission-aware execution policies.
- Guardrails and approval gates.
- Backward compatibility for supported existing tools.

Acceptance evidence:

- Invalid arguments are rejected before handler execution.
- Unauthorized operations are blocked or held for approval.
- Regression tests cover valid and invalid payloads.
- Audit records capture governance decisions.

### Phase 3 — Real Multi-Agent Coding Workflow

**Objective:** Workflownstrate a complete software engineering task handled by collaborating agents.

Deliverables:

- Planner-generated task plans.
- Executor-driven file modifications.
- Git worktree lifecycle integration.
- Governed tool execution.
- Test execution and evidence collection.
- Reviewer-driven code and result inspection.
- Structured task reports.

Acceptance evidence:

- A real coding task modifies files inside an isolated workspace.
- Tests execute against the resulting code.
- Reviewer decisions are recorded.
- The execution can be independently inspected and reproduced.

### Phase 4 — Model Provider Independence

**Objective:** Avoid unnecessary dependency on a single model provider.

Deliverables:

- Provider adapter interfaces.
- OpenAI-compatible integration.
- Provider configuration.
- Timeouts and error handling.
- Retry policies where appropriate.
- Deterministic mock provider for tests.

Acceptance evidence:

- Provider adapters follow a consistent contract.
- Tests run without paid API calls.
- Provider failures are handled and reported correctly.

### Phase 5 — Audit & Observability

**Objective:** Make agent execution transparent and traceable.

Deliverables:

- Structured audit events.
- Trace and task identifiers.
- Agent activity histories.
- Tool execution records.
- Failure diagnostics.
- Execution evidence reports.

Acceptance evidence:

- Each task can be traced through its workflow.
- Important decisions and tool actions are recorded.
- Reports can be generated from execution evidence.

### Phase 6 — Evaluation & Benchmarking

**Objective:** Measure system performance using reproducible evidence.

Deliverables:

- Evaluation framework.
- Standard task definitions.
- Success and failure criteria.
- Benchmark datasets.
- Repeatable test runs.
- Comparative evaluation reports.

Acceptance evidence:

- Results can be reproduced.
- Metrics have documented definitions.
- Failed evaluations are visible rather than hidden.

### Phase 7 — Agent & Tool SDK

**Objective:** Make the platform extensible for external developers.

Deliverables:

- Agent development interfaces.
- Tool development interfaces.
- Extension contracts.
- Provider integration guidance.
- Plugin architecture.
- Developer examples.

Acceptance evidence:

- External developers can create and register a custom tool.
- Developers can implement an agent using documented interfaces.
- Compatibility expectations are documented.

### Phase 8 — Developer Adoption & Stable Release

**Objective:** Prepare the project for sustainable open-source adoption.

Deliverables:

- Installation and quickstart guides.
- Practical end-to-end examples.
- Architecture and security documentation.
- Contribution guidelines.
- Changelog and release notes.
- Responsible disclosure guidance.
- Stable release criteria.

Acceptance evidence:

- New developers can complete the quickstart.
- Documentation matches the released software.
- CI and security checks meet release requirements.
- External contributions can be reviewed and integrated transparently.

## 9. Project Status

This project is developed incrementally. The following status labels distinguish implemented capabilities from future goals.

| Capability                               | Current Direction                          | Evidence |
| ---------------------------------------- | ------------------------------------------ | -------- |
| Planner / Executor / Reviewer foundation | Implemented foundation                     | `tests/test_end_to_end_calculator.py` |
| OpenAI-compatible provider adapter       | Implemented foundation                     | `tests/test_provider.py` |
| Tool registry                            | Implemented foundation                     | `tests/test_phase2.py` |
| Argument-aware guardrails                | Implemented foundation + adversarial tests | `tests/test_governance_adversarial.py`, `tests/test_executor_guardrail_integration.py` |
| Git worktree management                  | Implemented foundation                     | `tests/test_end_to_end_calculator.py` |
| Structured audit logging                 | Implemented foundation (JSONL persisted)   | `audit.jsonl` written by `Orchestrator._write_audit_jsonl` |
| Strict tool argument schemas             | Planned milestone                          | - |
| Complete real coding workflow            | Minimal end-to-end workflow verified           | `tests/test_end_to_end_calculator.py` |
| Reproducible evaluation framework        | Planned milestone                          | - |
| Public Agent and Tool SDK                | Planned milestone                          | - |

*Status descriptions must be updated as features are implemented, tested, and verified. An implemented foundation does not automatically mean production readiness.*

## 10. Quality & Verification Standards

We measure progress through evidence, not marketing claims.

| Area          | Required Evidence                                    |
| ------------- | ---------------------------------------------------- |
| Functionality | Working implementation and integration tests         |
| Reliability   | Regression tests and reproducible results            |
| Security      | Input validation, permissions, execution boundaries  |
| CI            | Successful workflow runs                             |
| Usability     | Verified installation and quickstart                 |
| Transparency  | Audit logs and execution reports                     |
| Evaluation    | Documented benchmarks and metrics                    |
| Adoption      | External users, contributors, and integrations       |
| Trust         | Changelog, release notes, security reporting process |

We do not claim a feature is complete merely because code has been added. It must be tested and its actual capabilities documented.

## 11. Getting Started

### Requirements

- Python 3.11 or later.
- Git.
- A supported operating system.
- A model provider configuration for model-backed workflows, where required.

### Clone the Repository

```bash
git clone https://github.com/kongali1720/kongali1720-multiagent-harness.git
cd kongali1720-multiagent-harness
```

### Run the Test Suite

```bash
python -m unittest discover -s tests -v
```

### Run the Current Agent Entry Point

```bash
python -m src.agent
```

Refer to the source code and provider documentation for the capabilities currently available. A complete end-to-end coding workflow is a development target and should not be assumed to be available through these commands until documented and verified.

## 12. Project Structure

```text
kongali1720-multiagent-harness/
├── .github/
│   └── workflows/
│       └── ci.yml
├── config/
│   └── policy.json
├── src/
│   ├── agent.py
│   ├── audit.py
│   ├── contracts.py
│   ├── engine.py
│   ├── executor.py
│   ├── guardrails.py
│   ├── planner.py
│   ├── reviewer.py
│   ├── worktrees.py
│   ├── providers/
│   └── tools/
├── tests/
├── README.md
└── ...
```

*This is an architectural overview. Refer to the repository for the current complete file inventory.*

## 13. Open-Source Collaboration

A project becomes valuable when developers can use it, inspect it, challenge it, and improve it.

We welcome:

- AI and multi-agent system developers.
- Python developers.
- Security engineers.
- Researchers in agent evaluation and orchestration.
- Open-source contributors.
- Developers building tools and provider integrations.

Contributions should be focused, testable, documented, and aligned with the project's engineering principles.

Before submitting a contribution:

1. Review the architecture and existing implementation.
2. Open or review an issue describing the proposed change.
3. Keep changes focused and backward-compatible where practical.
4. Add tests for new functionality and regressions.
5. Document new interfaces and behavior.
6. Submit a pull request with clear evidence.

## 14. Long-Term Ambition

Our ambition is global, but our progress must be earned.

We want KONGALI1720 Multi-Agent Harness to become a foundation developers can:

- Use to build collaborative AI systems.
- Study to understand multi-agent engineering.
- Extend with their own agents and tools.
- Integrate with different model providers.
- Trust through transparent execution and measurable evidence.

Galaxy Brain and other recognition may be milestones along the journey, but they are not the purpose of the project.

The purpose is to build software that creates real value for developers.

> We are not building AI for a workflownstration. We are building infrastructure developers can build upon.

---

<p align="center">   <strong>KONGALI1720 Multi-Agent Harness</strong> </p>

<p align="center">   BUILD · ORCHESTRATE · SECURE · EVALUATE · EXTEND </p>

<p align="center">   <strong>BUILD SOMETHING THE NEXT GENERATION CAN USE.</strong> </p>

<p align="center">
&#x20; Maintained by <a href="[https://github.com/kongali1720](https://github.com/kongali1720)">KONGALI1720</a>
</p>

---

## ☕ Support the Project

If this project has helped your research, learning, or security operations, consider supporting its continued development.

<div align="center">

<a href="https://www.paypal.com/paypalme/bungtempong99">
<img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000">
</a>

</div>

Your support helps sustain development, improve documentation,
maintain existing projects, build new tools, and dedicate more time
to open-source work.

---

<div align="center">

### BUILD · SECURE · ANALYZE · INNOVATE

**KONGALI1720 — Open Source Ecosystem**

</div>

---

## License

Licensed under the **Apache License 2.0**. See [LICENSE](LICENSE) and [NOTICE](NOTICE) for details.
