from fastapi import APIRouter, Depends
from app.core.database import get_session

router = APIRouter()

@router.get("/api/health")
def health():
    return {"status": "ok"}

@router.get("/api/health/db")
def health_db(session=Depends(get_session)):
    try:
        session.execute("SELECT 1")
        return {"db_status": "ok"}
    except Exception as e:
        return {"db_status": "error", "detail": str(e)}