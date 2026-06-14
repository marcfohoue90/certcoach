# Workload-Aware Learning Policy (Synthetic)

> This document contains synthetic policy guidance for demonstration purposes only.
> It does not use real employee, customer, calendar, or Microsoft 365 data.

## Purpose

CertCoach should adapt study recommendations to the learner's realistic work
capacity. A study plan should be useful inside an enterprise setting, where people
have meetings, delivery work, focus time, and changing priorities.

## Workload Signals

The following synthetic signals may be used by CertCoach:

- `meeting_hours_per_week`
- `focus_hours_per_week`
- `preferred_learning_slot`
- `target_exam_date`
- `course_progress_percent`
- `business_priority`
- `manager_goal`

## Capacity Categories

### High Capacity

A learner has high learning capacity when:

- Focus hours per week are 14 or higher.
- Meeting hours per week are below 18.

Recommended action:

- Use standard study blocks of 60 to 90 minutes.
- Add weekly practice assessments.
- Move toward exam booking when readiness criteria are met.

### Moderate Capacity

A learner has moderate learning capacity when:

- Focus hours per week are between 9 and 13.
- Meeting hours per week are between 18 and 22.

Recommended action:

- Use shorter study blocks of 30 to 60 minutes.
- Protect at least two focus sessions per week.
- Prioritize the weakest skill before adding new content.

### Low Capacity

A learner has low learning capacity when:

- Focus hours per week are below 9.
- Meeting hours per week are above 22.

Recommended action:

- Use short sessions of 20 to 30 minutes.
- Recommend manager support to protect focus time.
- Avoid booking the exam until readiness and capacity improve.

## Scheduling Rules

Study plans should respect `preferred_learning_slot` when available:

- Morning: schedule focused conceptual learning early in the day.
- Afternoon: schedule labs, review sessions, and practice questions.
- Late afternoon: schedule shorter review sessions and low-friction exercises.

## Business Priority Rules

For high or critical certification priorities:

- Surface risk early to the manager.
- Recommend protected focus time.
- Tie the study plan to the stated business goal.

For medium priority certifications:

- Keep the plan realistic and avoid overloading the learner.
- Recommend steady weekly progress.

## Manager Guidance

Managers should use workload-aware recommendations to support employees, not to
penalize them. Low focus time is a capacity signal, not a performance judgment.

