"""Manual-derived greeting Agent. Start with the documented ASGI command."""
from fastapi import FastAPI
from novaos_client_sdk import A2A_JSONRPC_PATH, AgentBuilder, SkillResult

agent = AgentBuilder(name="tutorial-greeting", version="0.1.0")


@agent.skill("greet", description="Greet a person by name")
async def greet(ctx, input_text: str) -> SkillResult:
    name = input_text.strip()
    if not name:
        return SkillResult(output="Provide a name.", status="FAILED")
    return SkillResult(output=f"Hello, {name}!")


app = FastAPI()
app.post(A2A_JSONRPC_PATH)(agent.asgi_endpoint())


@app.get("/health")
async def health():
    return {"status": "ok", "agent": "tutorial-greeting", "version": "0.1.0"}
