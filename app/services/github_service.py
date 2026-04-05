import httpx
from app.config import settings

BASE_URL = "https://api.github.com"

def get_headers():
    return {
        "Authorization": f"Bearer {settings.github_token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

async def fetch_repos(username: str):
    url = f"{BASE_URL}/users/{username}/repos"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers())
        response.raise_for_status()
        return response.json()

async def list_issues(owner: str, repo: str):
    url = f"{BASE_URL}/repos/{owner}/{repo}/issues"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers())
        response.raise_for_status()
        return response.json()

async def create_issue(owner: str, repo: str, title: str, body: str):
    url = f"{BASE_URL}/repos/{owner}/{repo}/issues"
    payload = {"title": title, "body": body}
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=payload, headers=get_headers())
        response.raise_for_status()
        return response.json()

async def fetch_commits(owner: str, repo: str):
    url = f"{BASE_URL}/repos/{owner}/{repo}/commits"
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=get_headers())
        response.raise_for_status()
        return response.json()