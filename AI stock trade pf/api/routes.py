from fastapi import APIRouter

router = APIRouter()

@router.get("/fraud/{trade_value}")
def predict_fraud(
    trade_value: float
):

    if trade_value > 1000000:

        return {
            "risk": "HIGH",
            "score": 95
        }

    return {
        "risk": "LOW",
        "score": 25
    }