
from datetime import datetime

from pydantic import BaseModel, Field, HttpUrl, field_validator


class RepositoryCreate(BaseModel):
    repository_name: str = Field(min_length=3, max_length=100)
    repository_url: HttpUrl

    @field_validator("repository_url")
    @classmethod
    def validate_github_url(cls, value):
        if value.host != "github.com":
            raise ValueError("Only GitHub repository URLs are allowed")

        return value


class RepositoryResponse(BaseModel):
    id: int
    repository_name: str
    repository_url: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }


class RepositoryCreateResponse(BaseModel):
    message: str
    repository_id: int
    repository_name: str
    repository_url: str
    created_at: datetime


class RepositoryDeleteResponse(BaseModel):
    message: str
    repository_id: int
