from fastapi import APIRouter
from app.database.mongodb import mongodb

router = APIRouter()


@router.get("/history")
async def get_history():

    predictions = list(
        mongodb.db.predictions.find().sort("created_at", -1)
    )

    for prediction in predictions:
        prediction["_id"] = str(prediction["_id"])

    return {
        "success": True,
        "total": len(predictions),
        "predictions": predictions
    }