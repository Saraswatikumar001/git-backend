from fastapi import APIRouter, HTTPException
from app.services import github_service
from app.services.models import CreateIssueRequest
import httpx

router = APIRouter(tags=["Issues"])

@router.get("/list-issues/{owner}/{repo}")
async def list_issues(owner: str, repo: str):
    try:
        return await github_service.list_issues(owner, repo)
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))

@router.post("/create-issue/{owner}/{repo}")
async def create_issue(owner: str, repo: str, body: CreateIssueRequest):
    try:
        return await github_service.create_issue(owner, repo, body.title, body.body)
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))