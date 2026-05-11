from fastapi import APIRouter
from sklearn.ensemble import RandomForestClassifier
from app.logs import logs

router = APIRouter()

# Train model
X = [
    [200, 5],
    [200, 10],
    [401, 50],
    [404, 30]
]

y = [0, 0, 1, 1]

model = RandomForestClassifier()
model.fit(X, y)

@router.get("/threat-report")
def threat_report():
    error_count = sum(1 for log in logs if log["status"] in [401, 404])
    total_requests = len(logs) if logs else 1

    prediction = model.predict([[401 if error_count > 2 else 200, total_requests]])

    return {
        "total_requests": total_requests,
        "error_count": error_count,
        "status": "suspicious" if prediction[0] == 1 else "normal"
    }
