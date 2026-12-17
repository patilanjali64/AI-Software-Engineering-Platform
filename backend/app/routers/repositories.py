from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.dependencies import get_db
from backend.app.models.repository import Repository
from backend.app.schemas.repository import (RepositoryCreate,RepositoryResponse,RepositoryCreateResponse, RepositoryDeleteResponse)
from sqlalchemy.exc import IntegrityError

router = APIRouter(
    prefix="/repositories",
    tags=["Repositories"]
)

@router.get("/", response_model=list[RepositoryResponse])
def get_repositories(
    db: Session = Depends(get_db)
):
    repositories = db.query(Repository).all()

    return repositories

@router.get("/{repository_id}", response_model=RepositoryResponse)
def get_repository_by_id(
    repository_id: int,
    db: Session = Depends(get_db)
):
    repository = db.query(Repository).filter(
        Repository.id == repository_id
    ).first()

    if repository is None:
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )

    return repository


@router.post("/",status_code=201,response_model=RepositoryCreateResponse)
def create_repository(
    repository_data: RepositoryCreate,
    db: Session = Depends(get_db)
):
    new_repository = Repository(
        repository_name=repository_data.repository_name,
        repository_url=str(repository_data.repository_url)
    )

    try:
        db.add(new_repository)
        db.commit()
        db.refresh(new_repository)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This repository URL already exists"
        )

    return {
        "message": "Repository saved successfully",
        "repository_id": new_repository.id,
        "repository_name": new_repository.repository_name,
        "repository_url": new_repository.repository_url,
        "created_at": new_repository.created_at
    }
@router.delete("/{repository_id}",response_model=RepositoryDeleteResponse)
def delete_repository(
    repository_id: int,
    db: Session = Depends(get_db)
):
    repository = db.query(Repository).filter(
        Repository.id == repository_id
    ).first()

    if repository is None:
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )

    db.delete(repository)
    db.commit()

    return {
        "message": "Repository deleted successfully",
        "repository_id": repository_id
    }

@router.put( "/{repository_id}", response_model=RepositoryCreateResponse)
def update_repository(
    repository_id: int,
    repository_data: RepositoryCreate,
    db: Session = Depends(get_db)
):
    repository = db.query(Repository).filter(
        Repository.id == repository_id
    ).first()

    if repository is None:
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )

    repository.repository_name = repository_data.repository_name
    repository.repository_url = str(repository_data.repository_url)

    try:
        db.commit()
        db.refresh(repository)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This repository URL already exists"
        )

    return {
        "message": "Repository updated successfully",
        "repository_id": repository.id,
        "repository_name": repository.repository_name,
        "repository_url": repository.repository_url,
        "created_at": repository.created_at
    }