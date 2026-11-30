"""A deterministic borrowing-policy Agent using the public NovaOS SDK."""

import json

from fastapi import FastAPI
from novaos_client_sdk import (
    A2A_JSONRPC_PATH,
    AgentBuilder,
    AgentExecutionContext,
    SkillResult,
)

AGENT_NAME = "tutorial-library-policy"
AGENT_VERSION = "0.1.0"
POLICY_REFERENCE = "cedar-sample"

app = FastAPI()
agent = AgentBuilder(name=AGENT_NAME, version=AGENT_VERSION)


def result(decision, titles, days, reason, *, status="COMPLETED") -> SkillResult:
    """Keep the human explanation and structured decision together."""
    data = {
        "decision": decision,
        "titles": titles,
        "days": days,
        "reason": reason,
        "reference_code": POLICY_REFERENCE if decision == "within_policy" else None,
        "reservation_created": False,
    }
    return SkillResult(
        output=f"{reason} No reservation was created.",
        status=status,
        error=reason if status == "REJECTED" else None,
        metadata=data,
    )


@agent.skill(
    "check-policy",
    description="Check borrowing rules without checking stock or creating a reservation.",
    input_modes=["text/plain"],
    output_modes=["text/plain", "application/json"],
)
async def check_policy(ctx: AgentExecutionContext, input_text: str) -> SkillResult:
    """The SDK supplies text; parse its JSON, then apply the fixed policy."""
    try:
        request = json.loads(input_text)
    except json.JSONDecodeError:
        return result(
            "invalid_input", None, None,
            'Send a JSON object, for example {"titles":["Cedar Atlas"],"days":7}.',
            status="REJECTED",
        )
    if not isinstance(request, dict):
        return result(
            "invalid_input", None, None,
            "Send a JSON object with a titles list and an integer days field.",
            status="REJECTED",
        )

    titles, days = request.get("titles"), request.get("days")
    if not isinstance(titles, list) or not titles:
        return result(
            "invalid_input", titles, days,
            "Provide titles as a nonempty list of book-title strings.",
            status="REJECTED",
        )
    if any(not isinstance(title, str) or not title.strip() for title in titles):
        return result(
            "invalid_input", titles, days,
            "Every title must be a nonempty string containing visible text.",
            status="REJECTED",
        )
    # bool is an int subclass in Python, but a JSON boolean is not a day count.
    if type(days) is not int:
        return result(
            "invalid_input", titles, days,
            "Provide days as a JSON integer, for example 7; do not use a boolean or string.",
            status="REJECTED",
        )

    reasons = []
    if len(titles) > 3:
        reasons.append("The policy permits at most 3 titles per request.")
    if not 1 <= days <= 14:
        reasons.append("The policy permits borrowing for 1 through 14 days.")
    if reasons:
        return result("outside_policy", titles, days, " ".join(reasons))
    return result(
        "within_policy", titles, days,
        f"The request is within the borrowing policy. Reference: {POLICY_REFERENCE}.",
    )


app.post(A2A_JSONRPC_PATH)(agent.asgi_endpoint())


@app.get("/health")
async def health():
    return {"status": "ok", "agent": AGENT_NAME, "version": AGENT_VERSION}
