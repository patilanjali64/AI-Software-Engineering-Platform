from fastapi import APIRouter

router = APIRouter(
    prefix="/system",
    tags=["System"]
)


@router.get("/info")
def get_system_info():
    return {
        "application": "AI Software Engineering Platform",
        "version": "1.0.0",
        "status": "Running"
    }