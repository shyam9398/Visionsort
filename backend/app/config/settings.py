from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / ".env")


class Settings:
    APP_NAME = "VisionSort API"

    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", 8000))

    MONGODB_URI = os.getenv(
        "MONGODB_URI",
        "mongodb://localhost:27017"
    )

    DATABASE_NAME = os.getenv(
        "DATABASE_NAME",
        "visionsort"
    )

    GOOGLE_API_KEY = os.getenv(
        "GOOGLE_API_KEY",
        ""
    )

    MODEL_PATH = os.getenv(
        "MODEL_PATH",
        str(BASE_DIR / "trained_models" / "best.pt")
    )

    UPLOAD_FOLDER = str(
        BASE_DIR / "uploads"
    )


settings = Settings()