from datetime import datetime
from app.database.mongodb import mongodb


class PredictionService:

    def save_prediction(self, prediction):

        prediction["created_at"] = datetime.utcnow()

        result = mongodb.db.predictions.insert_one(prediction)

        print("=" * 50)
        print("Prediction saved successfully")
        print("Database:", mongodb.db.name)
        print("Collection:", mongodb.db.predictions.name)
        print("Inserted ID:", result.inserted_id)
        print("=" * 50)

        return str(result.inserted_id)


prediction_service = PredictionService()