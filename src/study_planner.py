"""
Study Planner Agent
-------------------
Takes a role and a target certification, then generates a practical
study plan grounded in the company's approved documents (via Foundry IQ).
"""

import os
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


def generate_study_plan(role, certification):
    """Ask the Study Planner agent to build a study plan."""
    client = get_project_client()
    openai_client = client.get_openai_client()

    prompt = (
        f"Create a practical study plan for a {role} "
        f"preparing for the {certification} certification. "
        f"Base your answer on the approved certification guide. "
        f"Include recommended study hours, key skills to focus on, "
        f"and a simple week-by-week schedule. Cite the guide as your source."
    )

    response = openai_client.responses.create(
        input=[{"role": "user", "content": prompt}],
        extra_body={"agent_reference": {
            "name": "study-planner",
            "version": "3",
            "type": "agent_reference"
        }},
    )
    return response.output_text


if __name__ == "__main__":
    plan = generate_study_plan("Cloud Engineer", "AZ-204")
    print("STUDY PLAN:\n")
    print(plan)
