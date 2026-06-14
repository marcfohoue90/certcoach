# Exam Readiness Rules (Synthetic)

> ⚠️ This document contains SYNTHETIC data for demonstration purposes only.

## Readiness Criteria

A learner is considered READY for a certification exam when BOTH conditions are met:
- Practice score average is at least 75%
- Total study hours meet or exceed the recommended hours for that certification

## Decision Logic

| Practice Score | Study Hours | Readiness Verdict |
|----------------|-------------|-------------------|
| >= 75%         | >= recommended | READY |
| >= 75%         | < recommended  | ALMOST READY - add more practice hours |
| < 75%          | >= recommended | NOT READY - focus on weak areas |
| < 75%          | < recommended  | NOT READY - needs significant preparation |

## Historical Observation (Synthetic)
Learners with more than 20 study hours AND more than 75% on practice scores
show significantly stronger certification outcomes (pass rate above 85%).

Learners below these thresholds show a pass rate around 40%, so the system
recommends additional preparation before booking the exam.

## Recommendation Guidance
- If NOT READY: recommend targeted study on the lowest-scoring skill area, then re-assess.
- If ALMOST READY: recommend 3 to 5 additional hours of practice questions.
- If READY: recommend booking the exam and proceeding to the next certification in the path.
