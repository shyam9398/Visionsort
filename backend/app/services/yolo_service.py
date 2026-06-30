from ultralytics import YOLO
from app.config.settings import settings


class YOLOService:

    def __init__(self):

        print("Loading VisionSort Model...")

        self.model = YOLO(settings.MODEL_PATH)

        print("Model Loaded Successfully.")

    def predict(self, image_path):

        try:

            results = self.model.predict(
                source=image_path,
                verbose=False
            )

            return results

        except Exception as e:

            print("YOLO Error:", e)

            return []


yolo_service = YOLOService()