from fastapi import APIRouter

router = APIRouter(prefix="/interactions", tags=["interactions"])

@router.get("/")
def get_interactions():
    return {"message": "Interactions endpoint"}
