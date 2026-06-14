"""
Readiness Assessor Agent
------------------------
Analyzes a learner's practice score and study hours, then decides whether
they are ready for the certification exam. The decision rules are grounded
in the approved readiness-rules document (via Foundry IQ).

Verdicts: READY / ALMOST READY / NOT READY (with a recommended next step).
"""

import os
import json
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Load environment variables from the .env file in the parent folder
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

def get_project_client():
    """Connect to the Foundry project using Azure credentials."""
    endpoint = os.environ["AZURE_AI_PROJECT_ENDPOINT"]
    return AIProjectClient(
        endpoint=endpoint,
        credential=DefaultAzureCredential(),
    )


def assess_readiness(learner):
    """
    Ask the Readiness Assessor agent to evaluate one learner.
    'learner' is a dict with role, certification, practice_score_avg,
    hours_studied, and weakest_skill.
    """
    client = get_project_client()
    openai_client = client.get_openai_client()

    prompt = (
        f"Assess whether this learner is ready for their certification exam, "
        f"using the approved readiness rules. "
        f"Learner data: {json.dumps(learner)}. "
        f"Give a clear verdict (READY, ALMOST READY, or NOT READY), "
        f"explain your reasoning step by step, and recommend a next step. "
        f"Cite the readiness rules as your source."
    )

    response = openai_client.responses.create(
        input=[{"role": "user", "content": prompt}],
        extra_body={"agent_reference": {
            "name": "readiness-assessor",
            "version": "2",
            "type": "agent_reference"
        }},
    )
    return response.output_text


if __name__ == "__main__":
    # Quick test with one synthetic learner
    test_learner = {
        "learner_id": "L-1001",
        "role": "Cloud Engineer",
        "certification": "AZ-204",
        "practice_score_avg": 67,
        "hours_studied": 18,
        "weakest_skill": "Azure Functions"
    }
    verdict = assess_readiness(test_learner)
    print("READINESS ASSESSMENT:\n")
    print(verdict)
