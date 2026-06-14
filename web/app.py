"""
CertCoach - Web Application
---------------------------
A Flask web interface for the CertCoach multi-agent system.
Lets a user generate study plans and assess learner readiness through
two specialized Microsoft Foundry agents grounded with Foundry IQ.

All data is SYNTHETIC and for demonstration purposes only.
"""

import os
import json
import time
from datetime import date
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Load environment variables (endpoint) from the parent .env file
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

app = Flask(__name__)

# Agent versions (published versions connected to Foundry IQ)
LEARNING_PATH_CURATOR_VERSION = "3"
STUDY_PLANNER_VERSION = "3"
PRACTICE_QUESTION_GENERATOR_VERSION = "2"
READINESS_ASSESSOR_VERSION = "2"
MANAGER_INSIGHTS_VERSION = "2"
SAFETY_VERIFIER_VERSION = "2"

WORKFLOW_STEPS = [
    {
        "key": "learning_path",
        "title": "Learning Path Curator",
        "agent_name": "learning-path-curator",
        "version": LEARNING_PATH_CURATOR_VERSION,
    },
    {
        "key": "study_plan",
        "title": "Study Planner",
        "agent_name": "study-planner",
        "version": STUDY_PLANNER_VERSION,
    },
    {
        "key": "practice_questions",
        "title": "Practice Question Generator",
        "agent_name": "practice-question-generator",
        "version": PRACTICE_QUESTION_GENERATOR_VERSION,
    },
    {
        "key": "readiness",
        "title": "Readiness Assessor",
        "agent_name": "readiness-assessor",
        "version": READINESS_ASSESSOR_VERSION,
    },
    {
        "key": "manager_insights",
        "title": "Manager Insights",
        "agent_name": "manager-insights",
        "version": MANAGER_INSIGHTS_VERSION,
    },
    {
        "key": "safety",
        "title": "Safety Verifier",
        "agent_name": "safety-verifier",
        "version": SAFETY_VERIFIER_VERSION,
    },
]


def get_openai_client():
    """Connect to the Foundry project and return an OpenAI-compatible client."""
    endpoint = os.environ["AZURE_AI_PROJECT_ENDPOINT"]
    project_client = AIProjectClient(
        endpoint=endpoint,
        credential=DefaultAzureCredential(),
    )
    return project_client.get_openai_client()


def call_agent(agent_name, version, prompt, client=None):
    """Send a prompt to a specific Foundry agent and return its response text."""
    if client is None:
        client = get_openai_client()
    start = time.perf_counter()
    try:
        response = client.responses.create(
            input=[{"role": "user", "content": prompt}],
            extra_body={"agent_reference": {
                "name": agent_name,
                "version": version,
                "type": "agent_reference"
            }},
        )
        elapsed = time.perf_counter() - start
        print(f"[timing] {agent_name} v{version}: {elapsed:.2f}s")
        return response.output_text
    except Exception as error:
        elapsed = time.perf_counter() - start
        print(f"[timing] {agent_name} v{version}: failed after {elapsed:.2f}s")
        raise error


def load_learners():
    """Load synthetic learner data."""
    path = os.path.join(os.path.dirname(__file__), "..", "data", "learners.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def extract_verdict(text):
    """Extract the readiness verdict from an agent response."""
    verdict = "REVIEW"
    upper = text.upper()
    if "NOT READY" in upper:
        verdict = "NOT READY"
    elif "ALMOST READY" in upper:
        verdict = "ALMOST READY"
    elif "READY" in upper:
        verdict = "READY"
    return verdict


def format_json(data):
    """Return stable, readable JSON for prompts."""
    return json.dumps(data, indent=2)


def build_learning_path_prompt(learner):
    return (
        "I am testing CertCoach with synthetic data only.\n\n"
        "Identify the relevant learning path for this learner. Include the "
        "required skills, highest-priority topics, and why this certification "
        "fits the learner's role. Ground your answer in the approved "
        "certification guide and semantic model from the Foundry IQ knowledge "
        "base. Cite the specific source documents you used, such as "
        "certification-guide.md and semantic-model.md.\n\n"
        f"Learner data:\n{format_json(learner)}"
    )


def build_study_plan_prompt(learner):
    return (
        "I am testing CertCoach with synthetic data only.\n\n"
        "Create a practical, workload-aware study plan for this learner. Use "
        "the approved certification guide and workload learning policy. Include "
        "recommended study hours, key skills, week-by-week milestones, practice "
        "checkpoints, manager support actions, and source citations. Build the "
        "schedule from the current week toward the target exam date. Cite the "
        "specific Foundry IQ source documents you used, such as "
        "certification-guide.md, workload-learning-policy.md, and "
        "readiness-rules.md.\n\n"
        f"Current date: {date.today().isoformat()}\n\n"
        f"Learner data:\n{format_json(learner)}"
    )


def build_practice_questions_prompt(learner):
    return (
        "I am testing CertCoach with synthetic data only.\n\n"
        "Generate 5 practice questions for this learner's target certification "
        "and weakest skill area. These must be learning aids, not real exam "
        "questions. For each question include skill area, difficulty, scenario, "
        "question, answer choices, correct answer, short explanation, and source "
        "citation. Use the approved practice question policy and certification "
        "guide from the Foundry IQ knowledge base. Cite the specific source "
        "documents you used, such as practice-question-policy.md and "
        "certification-guide.md.\n\n"
        f"Learner data:\n{format_json(learner)}"
    )


def build_readiness_prompt(learner):
    return (
        "I am testing CertCoach with synthetic data only.\n\n"
        "Assess whether this learner is ready for their certification exam using "
        "the approved readiness rules. Give a clear verdict: READY, ALMOST "
        "READY, or NOT READY. Explain the reasoning step by step, include "
        "capacity and progress signals when relevant, recommend the next action, "
        "and cite the specific Foundry IQ source documents you used, such as "
        "readiness-rules.md, workload-learning-policy.md, and "
        "team-learning-report.md.\n\n"
        f"Learner data:\n{format_json(learner)}"
    )


def build_manager_insights_prompt(learners):
    return (
        "I am testing CertCoach with synthetic team data only.\n\n"
        "Create a manager-level certification readiness summary for this team. "
        "Include total learners, readiness summary, risk areas, common weak "
        "skills, capacity constraints, business impact, and recommended manager "
        "actions. Use synthetic identifiers only. Use the manager insights "
        "policy, workload policy, team learning report, readiness rules, and "
        "semantic model from the Foundry IQ knowledge base. Cite the specific "
        "source documents you used, such as manager-insights-policy.md, "
        "team-learning-report.md, workload-learning-policy.md, and "
        "semantic-model.md.\n\n"
        f"Team data:\n{format_json(learners)}"
    )


def build_safety_prompt(learner, workflow_outputs):
    reviewed_output = {
        "learner_id": learner.get("learner_id"),
        "certification": learner.get("certification"),
        "workflow_outputs": workflow_outputs,
    }
    return (
        "I am testing CertCoach with synthetic data only.\n\n"
        "Review the following CertCoach output for Responsible AI compliance. "
        "Check that it uses synthetic identifiers only, avoids PII, avoids "
        "secrets or credentials, frames verdicts as recommendations, includes "
        "practical next steps, cites approved sources when possible, and keeps "
        "human oversight. Use responsible-ai-policy.md from the Foundry IQ "
        "knowledge base when reviewing. Return PASS or REVIEW with concise "
        "reasons and cite responsible-ai-policy.md when possible.\n\n"
        f"Output to review:\n{format_json(reviewed_output)}"
    )


def get_step_config(step_key):
    """Return the workflow step metadata for a key."""
    for step in WORKFLOW_STEPS:
        if step["key"] == step_key:
            return step
    raise ValueError(f"Unknown workflow step: {step_key}")


def build_prompt_for_step(step_key, learner, workflow_outputs=None):
    """Build the right prompt for one workflow step."""
    workflow_outputs = workflow_outputs or {}
    if step_key == "learning_path":
        return build_learning_path_prompt(learner)
    if step_key == "study_plan":
        return build_study_plan_prompt(learner)
    if step_key == "practice_questions":
        return build_practice_questions_prompt(learner)
    if step_key == "readiness":
        return build_readiness_prompt(learner)
    if step_key == "manager_insights":
        return build_manager_insights_prompt(load_learners())
    if step_key == "safety":
        return build_safety_prompt(learner, workflow_outputs)
    raise ValueError(f"Unknown workflow step: {step_key}")


def public_error(error):
    """Return a readable error message without exposing environment values."""
    return f"{type(error).__name__}: {str(error)[:500]}"


def summarize_step(step_key, learner, result):
    """Create a short UI summary without changing the agent output."""
    certification = learner.get("certification", "the certification")
    role = learner.get("role", "the learner role")
    weakest_skill = learner.get("weakest_skill", "the weakest skill")
    secondary_skill = learner.get("secondary_weak_skill", "secondary weak skills")
    focus_hours = learner.get("focus_hours_per_week", "available")
    preferred_slot = learner.get("preferred_learning_slot", "preferred")
    practice_score = learner.get("practice_score_avg", "current")
    hours_studied = learner.get("hours_studied", "current")
    recommended_hours = learner.get("recommended_study_hours", "recommended")

    if step_key == "learning_path":
        return (
            f"Mapped {certification} to the {role} role and prioritized "
            f"{weakest_skill}."
        )
    if step_key == "study_plan":
        return (
            "Created a workload-aware study plan around "
            f"{focus_hours} focus hours/week and {preferred_slot} study slots."
        )
    if step_key == "practice_questions":
        return (
            f"Generated targeted practice for {weakest_skill}, with support for "
            f"{secondary_skill}."
        )
    if step_key == "readiness":
        verdict = extract_verdict(result)
        return (
            f"{verdict}: score {practice_score}% and "
            f"{hours_studied}/{recommended_hours} study hours."
        )
    if step_key == "manager_insights":
        return (
            "Summarized team readiness, capacity risks, weak skills, and "
            "manager actions."
        )
    if step_key == "safety":
        status = "PASS" if "PASS" in result.upper() else "REVIEW"
        return (
            f"Safety {status}: checked synthetic IDs, PII avoidance, citations, "
            "and human oversight."
        )
    return "Agent response completed."


def run_workflow_step(step_key, learner, workflow_outputs=None):
    """Run one workflow agent and return structured timing/result metadata."""
    step = get_step_config(step_key)
    prompt = build_prompt_for_step(step_key, learner, workflow_outputs)
    start = time.perf_counter()
    result = call_agent(step["agent_name"], step["version"], prompt)
    elapsed = time.perf_counter() - start
    return {
        "key": step["key"],
        "title": step["title"],
        "agent_name": step["agent_name"],
        "version": step["version"],
        "status": "done",
        "timing_seconds": round(elapsed, 2),
        "summary": summarize_step(step_key, learner, result),
        "result": result,
    }


@app.route("/")
def index():
    """Main page: shows the list of synthetic learners."""
    learners = load_learners()
    return render_template("index.html", learners=learners)


@app.route("/api/plan", methods=["POST"])
def api_plan():
    """Study Planner agent endpoint."""
    data = request.get_json() or {}
    prompt = build_study_plan_prompt(data)
    try:
        result = call_agent("study-planner", STUDY_PLANNER_VERSION, prompt)
        return jsonify({"ok": True, "result": result})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)})


@app.route("/api/assess", methods=["POST"])
def api_assess():
    """Readiness Assessor agent endpoint."""
    learner = request.get_json()
    prompt = build_readiness_prompt(learner)
    try:
        result = call_agent("readiness-assessor", READINESS_ASSESSOR_VERSION, prompt)
        verdict = extract_verdict(result)
        return jsonify({"ok": True, "result": result, "verdict": verdict})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)})


@app.route("/api/workflow", methods=["POST"])
def api_workflow():
    """Run the full CertCoach multi-agent workflow for one learner and team."""
    learner = request.get_json() or {}
    total_start = time.perf_counter()
    workflow_outputs = {}
    steps = []

    for step in WORKFLOW_STEPS:
        try:
            step_result = run_workflow_step(
                step["key"],
                learner,
                workflow_outputs,
            )
            workflow_outputs[step["key"]] = step_result["result"]
            steps.append(step_result)
        except Exception as error:
            elapsed = time.perf_counter() - total_start
            failed_step = {
                "key": step["key"],
                "title": step["title"],
                "agent_name": step["agent_name"],
                "version": step["version"],
                "status": "failed",
                "error": public_error(error),
            }
            steps.append(failed_step)
            print(f"[timing] workflow: failed after {elapsed:.2f}s")
            return jsonify({
                "ok": False,
                "error": f"{step['title']} failed. {public_error(error)}",
                "failed_agent": failed_step,
                "steps": steps,
                "results": workflow_outputs,
                "verdict": extract_verdict(workflow_outputs.get("readiness", "")),
                "total_seconds": round(elapsed, 2),
            })

    total_elapsed = time.perf_counter() - total_start
    print(f"[timing] workflow total: {total_elapsed:.2f}s")
    return jsonify({
        "ok": True,
        "verdict": extract_verdict(workflow_outputs.get("readiness", "")),
        "trace": [
            f"{step['agent_name']} v{step['version']}"
            for step in WORKFLOW_STEPS
        ],
        "steps": steps,
        "results": workflow_outputs,
        "total_seconds": round(total_elapsed, 2),
    })


@app.route("/api/workflow-step", methods=["POST"])
def api_workflow_step():
    """Run one workflow step so the UI can update the demo timeline live."""
    payload = request.get_json() or {}
    step_key = payload.get("step")
    learner = payload.get("learner") or {}
    workflow_outputs = payload.get("workflow_outputs") or {}

    try:
        step_result = run_workflow_step(step_key, learner, workflow_outputs)
        response = {"ok": True, "step": step_result}
        if step_key == "readiness":
            response["verdict"] = extract_verdict(step_result["result"])
        if step_key == "safety":
            upper = step_result["result"].upper()
            response["safety"] = "PASS" if "PASS" in upper else "REVIEW"
        return jsonify(response)
    except Exception as error:
        try:
            step = get_step_config(step_key)
        except Exception:
            step = {
                "key": step_key or "unknown",
                "title": "Unknown Step",
                "agent_name": "unknown",
                "version": "unknown",
            }
        return jsonify({
            "ok": False,
            "error": f"{step['title']} failed. {public_error(error)}",
            "failed_agent": {
                "key": step["key"],
                "title": step["title"],
                "agent_name": step["agent_name"],
                "version": step["version"],
                "status": "failed",
                "error": public_error(error),
            },
        })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
