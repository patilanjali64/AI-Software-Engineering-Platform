from fastapi import FastAPI
from pydantic import BaseModel, Field, HttpUrl, field_validator
from backend.app.routers.system import router as system_router
from backend.app.routers.repositories import router as repository_router

app = FastAPI(
  title="AI Software Engineering Platform",
  description="An AI-powered platform for software repository analysis",
  version="1.0.0"
)


# Register the System router here
app.include_router(system_router)
app.include_router(repository_router)

@app.get("/")
def home():
  return {
    "message": "Welcome to AI Software Engineering Platform",
    "status": "Running"
  }

@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "application": "AI Software Engineering Platform"
    }

class RepositoryRequest(BaseModel):
    repository_name: str = Field(
        min_length=3,
        max_length=50
    )

    repository_url: HttpUrl

    @field_validator("repository_url")
    @classmethod
    def validate_github_url(cls, value):
        if value.host != "github.com":
            raise ValueError("Only GitHub repository URLs are allowed")

        return value


@app.post("/repositories")
def create_repository(repository: RepositoryRequest):

    return {
        "message": "Repository received successfully",
        "repository_name": repository.repository_name,
        "repository_url": repository.repository_url
    }

@app.get("/repositories/{repository_id}")
def get_repository(repository_id: int):
    return {
        "message": "Repository fetched successfully",
        "repository_id": repository_id
    }


@app.get("/search")
def search_repositories(
    language: str | None = None,
    limit: int = 10
):
    return {
        "message": "Repositories searched successfully",
        "language": language,
        "limit": limit
    }