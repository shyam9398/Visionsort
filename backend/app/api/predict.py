from fastapi import APIRouter, UploadFile, File
from app.services.yolo_service import yolo_service
from app.services.prediction_service import prediction_service
from app.services.gemini_service import gemini_service
from app.utils.waste_info import WASTE_INFO

import shutil
import os

router = APIRouter()

UPLOAD_FOLDER = "uploads"


@router.post("/predict")
async def predict(file: UploadFile = File(...)):

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    results = yolo_service.predict(file_path)

    detections = []

    if not results:
        return {
            "success": False,
            "message": "Prediction failed."
        }

    for result in results:

        if result.boxes is None:
            continue

        for box in result.boxes:

            class_id = int(box.cls[0])

            confidence = float(box.conf[0])

            waste_type = result.names[class_id].upper()

            info = WASTE_INFO.get(
                waste_type,
                {
                    "recyclable": False,
                    "bin_color": "Unknown",
                    "disposal_method": "Unknown",
                    "description": "Unknown Waste"
                }
            )

            ai_text = gemini_service.explain(waste_type)

            prediction = {
                "filename": file.filename,
                "image_path": file_path,
                "waste_type": waste_type,
                "confidence": round(confidence * 100, 2),
                "recyclable": info["recyclable"],
                "bin_color": info["bin_color"],
                "disposal_method": info["disposal_method"],
                "description": info["description"],
                "ai_explanation": ai_text
            }

            prediction_service.save_prediction(prediction)
            response_prediction = prediction.copy()
            response_prediction.pop("_id", None)
            detections.append(response_prediction)
            

    return {
        "success": True,
        "filename": file.filename,
        "total_objects": len(detections),
        "detections": detections
    }