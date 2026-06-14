# CertCoach - Multi-Agent Certification Readiness Console

CertCoach is a Microsoft Foundry multi-agent demo for the **Microsoft Agents League - Reasoning Agents** track.

It helps an organization understand which synthetic learners are ready for certification exams, which learners need more preparation, and what managers should do next before paying for exam bookings.

All data and documents in this repository are synthetic and for demonstration only.

## Demo Video

Watch the 2-minute demo: [CertCoach Demo](https://youtu.be/uEC2VF-ZbVo)

## Problem

Companies invest in technical certifications, but managers often lack a clear, evidence-based view of:

- who is ready to book an exam;
- who is almost ready but needs a short practice push;
- who is not ready and should delay booking;
- which skill gaps are common across the team;
- how workload and focus time affect learning readiness.

Booking exams too early can waste money and reduce learner confidence.

## Solution

CertCoach orchestrates six specialized agents hosted in Microsoft Foundry. The agents use a Foundry IQ knowledge base built from approved synthetic documents in `docs/`.

The web app provides a demo-focused cockpit:

- left column: selectable learner roster;
- right column: live six-step agent timeline;
- top result: final readiness verdict and Responsible AI safety status;
- each agent response displays citations when returned by Foundry IQ.

## Agents

| Agent | Version | Role |
| --- | --- | --- |
| `learning-path-curator` | 3 | Maps the learner role and target certification to required skills and priorities. |
| `study-planner` | 3 | Creates a workload-aware study plan using certification and workload guidance. |
| `practice-question-generator` | 2 | Generates grounded practice questions for the learner's weakest skill. |
| `readiness-assessor` | 2 | Applies readiness rules and returns READY, ALMOST READY, or NOT READY. |
| `manager-insights` | 2 | Summarizes team readiness, risk areas, weak skills, and manager actions. |
| `safety-verifier` | 2 | Checks the workflow output for Responsible AI and privacy compliance. |

## Architecture

![CertCoach architecture](docs/assets/certcoach-architecture.png)

A full-resolution diagram and an editable source file are in `docs/` (`architecture.drawio`).

```mermaid
flowchart TD
    User[Manager / Learner] --> Web[Flask Web App]
    Web --> Orchestrator[Workflow Orchestrator]
    Orchestrator --> A1[Learning Path Curator]
    Orchestrator --> A2[Study Planner]
    Orchestrator --> A3[Practice Question Generator]
    Orchestrator --> A4[Readiness Assessor]
    Orchestrator --> A5[Manager Insights]
    Orchestrator --> A6[Safety Verifier]
    A1 --> IQ[Foundry IQ Knowledge Base]
    A2 --> IQ
    A3 --> IQ
    A4 --> IQ
    A5 --> IQ
    A6 --> IQ
    IQ --> Docs[Synthetic Documents]
    Web --> Data[Synthetic Learner Data]
```

## Orchestration Flow

```text
Selected learner
  -> Learning Path Curator
  -> Study Planner
  -> Practice Question Generator
  -> Readiness Assessor
  -> Manager Insights
  -> Safety Verifier
  -> Final verdict + manager recommendation
```

The Flask backend exposes:

- `/api/workflow-step` for the live demo stepper;
- `/api/workflow` for a complete sequential workflow run;
- `/api/plan` and `/api/assess` for focused single-agent checks.

The backend logs timing for each agent call and total workflow duration.

## Microsoft IQ Scope

CertCoach is intentionally honest about its Microsoft IQ scope.

Implemented:

- **Foundry IQ** is used as the grounding layer for retrieval and citations.
- Agents are connected to a Foundry IQ knowledge base built from approved synthetic documents.

Simulated with synthetic data:

- Work context signals such as meeting hours, focus hours, and preferred learning slot.
- A lightweight semantic model containing learner, role, certification, skill, readiness verdict, and manager insight concepts.

Not implemented:

- Direct Microsoft 365 Work IQ integration.
- Direct Microsoft Fabric IQ integration.

## Foundry IQ Grounding

The agents are connected to a Foundry IQ knowledge base built from the synthetic documents in `docs/`.

Key documents include:

- `certification-guide.md`
- `readiness-rules.md`
- `practice-question-policy.md`
- `workload-learning-policy.md`
- `manager-insights-policy.md`
- `responsible-ai-policy.md`
- `team-learning-report.md`
- `semantic-model.md`

Prompts explicitly ask agents to cite the source documents they use.

## Observability

The Flask backend prints timing logs for each agent call and the total workflow duration. This helps measure demo speed and understand where latency occurs during orchestration.

Example timing output:

```text
[timing] learning-path-curator v3: 13.59s
[timing] readiness-assessor v2: 10.78s
[timing] safety-verifier v2: 5.08s
[timing] workflow total: 81.50s
```

The web UI also shows timing per completed agent step when the workflow is run.

## Synthetic Data

Learner data is stored in `data/learners.json`.

The dataset uses fabricated identifiers such as:

- `L-1001`
- `EMP-001`
- `MGR-001`
- `TEAM-CLOUD`

No real employee names, emails, customer records, credentials, or confidential company data are used.

## Responsible AI

CertCoach is designed as a recommendation tool, not an automated HR decision system.

Safety principles:

- synthetic data only;
- no PII;
- agents are grounded in Foundry IQ and cite source documents when available;
- users are transparent that they are interacting with an AI-assisted workflow;
- readiness verdicts are recommendations, not automatic HR decisions;
- managers keep the final decision;
- the Safety Verifier checks final workflow output.

## Project Structure

```text
certcoach/
├── data/
│   └── learners.json
├── docs/
│   ├── certification-guide.md
│   ├── readiness-rules.md
│   ├── practice-question-policy.md
│   ├── workload-learning-policy.md
│   ├── manager-insights-policy.md
│   ├── responsible-ai-policy.md
│   ├── team-learning-report.md
│   └── semantic-model.md
├── evals/
│   ├── evaluation_cases.json
│   └── run_evals.py
├── src/
│   ├── main.py
│   ├── study_planner.py
│   └── readiness_assessor.py
├── web/
│   ├── app.py
│   └── templates/
│       └── index.html
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

**Note on `src/` vs `web/`:**
- `web/` is the complete CertCoach application. It orchestrates all six Foundry agents through the workflow and serves the demo console UI. This is the main deliverable.
- `src/` is a minimal two-agent console example (Study Planner + Readiness Assessor). It is kept as a simple, readable illustration of the core Foundry IQ grounding pattern, useful to understand the project without the full web layer.

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Copy the environment template:

```powershell
copy .env.example .env
```

Set your Foundry project endpoint in `.env`:

```text
AZURE_AI_PROJECT_ENDPOINT=your-project-endpoint-here
```

Sign in to Azure:

```powershell
az login
```

Run the web demo:

```powershell
cd web
python app.py
```

Open:

```text
http://localhost:5000
```

## Demo Flow

For a two-minute video:

1. Open the web app.
2. Keep `L-1001` selected or select another synthetic learner.
3. Click **Run full workflow**.
4. Show the live six-agent timeline.
5. Highlight the final readiness verdict.
6. Highlight `Safety: PASS`.
7. Briefly show that citations are visible in the agent responses.

## Evaluations

Run lightweight local evaluations:

```powershell
python evals\run_evals.py
```

The evals check:

- READY / ALMOST READY / NOT READY business logic;
- absence of email-like PII in sample outputs;
- human oversight framing;
- synthetic learner identifiers;
- absence of obvious secret patterns in learner data.

Current result:

```text
18/18 evaluations passed
```

## Known Limitations

- This demo uses Foundry IQ as the implemented Microsoft IQ layer.
- Work context and semantic reasoning are represented with synthetic data, not live Microsoft 365 or Microsoft Fabric integrations.
- Hosted Agent deployment is described as a future production path, not implemented in this repository.

## Security Notes

- `.env` is ignored by Git.
- `.env.example` contains placeholder values only.
- The Foundry endpoint is read from `AZURE_AI_PROJECT_ENDPOINT`.
- No credentials are hardcoded in the codebase.

## Built For

Microsoft Agents League Hackathon - Reasoning Agents track.

Built by Marc Fohoue.
