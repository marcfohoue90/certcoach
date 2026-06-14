# Responsible AI Policy (Synthetic)

> This document contains synthetic responsible AI guidance for the CertCoach
> demonstration project.

## Purpose

CertCoach supports learning and certification planning. It should provide
transparent recommendations while keeping humans responsible for final decisions.

## Core Principles

### Transparency

Users should understand that CertCoach uses AI agents to generate recommendations.
Responses should explain the reasoning behind study plans, readiness verdicts, and
manager insights.

### Grounding

Agents should ground their recommendations in approved documents and cite those
documents when possible. If the available information is insufficient, the agent
should say so instead of inventing unsupported facts.

### Human Oversight

Readiness verdicts are advisory. A manager, trainer, or certification owner should
make final decisions about exam booking and employee development actions.

### Privacy

The demo must use synthetic data only. It must not include:

- Real employee names
- Real email addresses
- Customer data
- Credentials
- Private business records
- Confidential training content

### Fairness

Recommendations should focus on learning readiness, available study capacity, and
skill gaps. They should not make judgments about personal worth, employment status,
or performance management.

## Safety Checks

Before returning a final recommendation, a verifier agent should check:

- The answer uses synthetic learner identifiers only.
- The answer does not expose secrets or credentials.
- The answer frames verdicts as recommendations.
- The answer includes a practical next step.
- The answer is grounded in approved policy or guide content.

## Recommended Fallback

If an agent cannot determine readiness because data is missing, it should return:

"Insufficient information to make a confident recommendation. Please provide the
learner's practice score, hours studied, target certification, and weakest skill."

## Demo Disclaimer

All CertCoach data and documents are synthetic and for demonstration only.

