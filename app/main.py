from fastapi import FastAPI

from app.agent.orchestrator import AgentOrchestrator
from app.core.schemas import AgentResponse, CustomerRequest
from app.core.settings import settings

app = FastAPI(title=settings.app_name, version=settings.app_version)
orchestrator = AgentOrchestrator()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/v1/agent/respond", response_model=AgentResponse)
def respond(request: CustomerRequest) -> AgentResponse:
    return orchestrator.run(request)
