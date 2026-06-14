# CertCoach Semantic Model (Synthetic)

> This document defines the synthetic business concepts used by CertCoach.
> It is a lightweight semantic model for the hackathon demo.

## Purpose

CertCoach uses shared business meaning to connect learners, roles, certifications,
skills, study plans, readiness rules, and manager insights.

## Core Entities

### Learner

A synthetic person preparing for a certification.

Key fields:

- learner_id
- employee_code
- role
- team_id
- certification
- practice_score_avg
- hours_studied
- weakest_skill
- focus_hours_per_week
- meeting_hours_per_week

### Team

A synthetic organizational group that owns learning goals and certification risk.

Key fields:

- team_id
- team_name
- manager_id
- manager_goal

### Role

The learner's job function. Role determines likely certification path and relevant
skill areas.

Example roles:

- Cloud Engineer
- DevOps Engineer
- Data Engineer
- Security Engineer

### Certification

The target credential connected to a role.

Example certifications:

- AZ-204
- AZ-400
- DP-203
- AZ-500

### Skill

A capability required for a certification.

Example skills:

- Azure Functions
- Monitoring
- Data security
- Security operations

### Study Plan

A schedule that translates certification requirements into realistic learning
actions.

Inputs:

- role
- certification
- weakest_skill
- recommended_study_hours
- focus_hours_per_week
- preferred_learning_slot

Outputs:

- weekly milestones
- recommended study blocks
- target skill areas
- practice checkpoints

### Readiness Verdict

A recommendation that summarizes exam readiness.

Allowed values:

- READY
- ALMOST READY
- NOT READY

### Manager Insight

A team-level recommendation that helps the manager prioritize support.

Examples:

- protect focus time
- delay exam booking
- schedule targeted practice
- prioritize high-risk certification tracks

## Relationships

- A learner belongs to one team.
- A learner targets one certification at a time.
- A certification requires multiple skills.
- A role maps to one primary certification path.
- A study plan is generated for one learner and one certification.
- A readiness verdict is based on score, hours, progress, and capacity.
- A manager insight summarizes multiple learner states.

## Readiness Rule Summary

READY requires:

- Practice score average of at least 75%.
- Study hours at or above the recommended level.

ALMOST READY applies when:

- Practice score is at least 75%.
- Study hours are still below the recommended level.

NOT READY applies when:

- Practice score is below 75%, even if the learner has studied many hours.

## Safety Boundary

This semantic model supports learning recommendations only. It should not be used
for employment decisions, disciplinary actions, or automated HR decisions.

