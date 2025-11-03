from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Dict
import uuid
import db
import kb_agent
import logger
import shutdown

app = FastAPI()
templates = Jinja2Templates(directory="templates")

kb_agent.load_knowledge_base()

class QueryRequest(BaseModel):
    caller_id: str
    question: str


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request) -> HTMLResponse:
    pending_requests = db.get_pending_requests()
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "requests": pending_requests,
        },  
    )


@app.post("/create_query")
async def create_query(data: QueryRequest):
    response, needs_help = kb_agent.handle_question(data.question)
    request_id = str(uuid.uuid4())
    db.create_request(request_id, data.question, data.caller_id)

    # If not pending, resolve immediately
    if not needs_help:
        db.resolve_request(request_id, response)
        kb_agent.knowledge_base[data.question.lower()] = response

    return JSONResponse(
        content={
            "request_id": request_id,
            "pending": needs_help,
            "response": None if needs_help else response,
        }
    )


@app.get("/check_query/{request_id}")
async def check_query(request_id: str):
    result = db.get_request_by_id(request_id)
    if result is None:
        return JSONResponse(status_code=404, content={"error": "Request not found"})

    status = result[2]
    if status == "RESOLVED":
        return JSONResponse(
            content={
                "status": "RESOLVED",
                "response": result[5],
            }
        )
    else:
        return JSONResponse(content={"status": "PENDING"})


@app.post("/resolve")
async def resolve_request(
    request_id: str = Form(..., description="The unique request ID to resolve"),
    response: str = Form(..., description="Response text to be saved for the request")
):
    db.resolve_request(request_id, response)

    resolved_req = db.get_request_by_id(request_id)
    caller_id = resolved_req[6]
    question = resolved_req[1]
    kb_agent.knowledge_base[question.lower()] = response

    return {"message": f"Request {request_id} resolved successfully!"}
