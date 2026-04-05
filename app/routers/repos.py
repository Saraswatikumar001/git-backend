from fastapi import APIRouter, HTTPException
from app.services import github_service
import httpx

router = APIRouter(prefix="/repos", tags=["Repositories"])

@router.get("/{username}")
async def get_repos(username: str):
    try:
        return await github_service.fetch_repos(username)
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))