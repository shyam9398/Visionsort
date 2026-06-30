from pymongo import MongoClient
from app.config.settings import settings

class MongoDB:

    def __init__(self):
        print("Connecting to MongoDB...")

        self.client = MongoClient(settings.MONGODB_URI)

        self.db = self.client[settings.DATABASE_NAME]

        print("MongoDB Connected Successfully!")

mongodb = MongoDB()