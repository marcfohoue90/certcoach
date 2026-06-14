"""
CertCoach - Main Orchestrator
-----------------------------
Coordinates the two agents to demonstrate multi-step reasoning:

  1. The Study Planner builds a study plan for a role + certification.
  2. The Readiness Assessor evaluates each learner's readiness.
  3. A simple team summary is printed for the manager.

All data is SYNTHETIC and for demonstration only.
"""

import json
import os
from dotenv import load_dotenv

from study_planner import generate_study_plan
from readiness_assessor import assess_readiness

# Load environment variables from .env (endpoint, etc.)
load_dotenv()


def load_learners(path="../data/learners.json"):
    """Load the synthetic learner data."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def run():
    print("=" * 60)
    print("CertCoach - Multi-Agent Certification Assistant")
    print("(All data is synthetic, for demonstration only)")
    print("=" * 60)

    # STEP 1 - Study Planner builds a plan for one role
    print("\n[AGENT 1: STUDY PLANNER]")
    print("-" * 60)
    plan = generate_study_plan("Cloud Engineer", "AZ-204")
    print(plan)

    # STEP 2 - Readiness Assessor evaluates each learner
    learners = load_learners()
    print("\n\n[AGENT 2: READINESS ASSESSOR]")
    print("-" * 60)
    for learner in learners:
        print(f"\nLearner {learner['learner_id']} ({learner['role']} - "
              f"{learner['certification']}):")
        verdict = assess_readiness(learner)
        print(verdict)
        print("-" * 40)

    print("\n" + "=" * 60)
    print("Done. Two agents collaborated: planning + assessment.")
    print("=" * 60)


if __name__ == "__main__":
    run()
