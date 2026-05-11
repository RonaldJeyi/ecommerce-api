from fastapi import APIRouter

router = APIRouter()

logs = []

def log_request(endpoint: str, status: int):
    logs.append({
        "endpoint": endpoint,
        "status": status
    })

@router.get("/logs")
def get_logs():
    return logs
