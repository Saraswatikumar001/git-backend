from fastapi import FastAPI
from app.routers import repos, issues, commits
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="GitHub Cloud Connector",
    description="Connects to GitHub API for repos, issues, and commits",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://github-collab-frontend-eta.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(repos.router)
app.include_router(issues.router)
app.include_router(commits.router)

@app.get("/", tags=["Health"])
async def root():
    return {"status": "ok", "message": "GitHub Connector is running"}