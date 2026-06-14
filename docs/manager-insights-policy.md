# Manager Insights Policy (Synthetic)

> This document contains synthetic guidance for demonstration purposes only.
> It is designed for a hackathon enterprise learning scenario.

## Purpose

The Manager Insights Agent helps managers understand certification readiness across
a team. It should summarize readiness, risk, skill gaps, and recommended next
actions without exposing unnecessary personal detail.

## Required Manager Summary

A manager-level summary should include:

- Total number of learners.
- Count of READY learners.
- Count of ALMOST READY learners.
- Count of NOT READY learners.
- Learners at high or medium risk.
- Most common weak skill areas.
- Certifications with business-critical priority.
- Recommended manager actions.

## Readiness Grouping

The agent should group learners into:

- READY: likely ready to book or proceed to final review.
- ALMOST READY: close to readiness but needs limited additional work.
- NOT READY: needs targeted preparation before exam booking.

## Risk Factors

Risk should increase when one or more of these conditions are present:

- Practice score average below 75%.
- Study hours below recommended hours.
- Course progress below 70%.
- Focus hours below 9 per week.
- Meeting hours above 22 per week.
- Business priority is High or Critical.
- Target exam date is close and readiness criteria are not met.

## Recommended Manager Actions

Managers should receive practical actions such as:

- Protect focus time for high-risk learners.
- Delay exam booking for learners below readiness threshold.
- Assign targeted practice on common weak skills.
- Pair ready learners with almost-ready learners for review sessions.
- Review team capacity before setting certification deadlines.

## Privacy Guidance

Manager insights should use learner identifiers such as `L-1001` or synthetic
employee codes such as `EMP-001`. The system should not expose names, emails,
addresses, or personal details.

## Decision Guidance

CertCoach outputs are recommendations. A human manager should make the final
decision about exam booking, coaching, scheduling, or escalation.

