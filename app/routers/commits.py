from fastapi import APIRouter, HTTPException
from app.services import github_service
import httpx

router = APIRouter(prefix="/commits", tags=["Commits"])

@router.get("/{owner}/{repo}")
async def get_commits(owner: str, repo: str):
    try:
        return await github_service.fetch_commits(owner, repo)
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))