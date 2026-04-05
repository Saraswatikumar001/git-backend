from pydantic import BaseModel

class CreateIssueRequest(BaseModel):
    title: str
    body: str = ""

class IssueResponse(BaseModel):
    id: int
    number: int
    title: str
    state: str
    html_url: str