import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

def get_db_connection():
    try:
        client = MongoClient(os.getenv("MONGO_URI"), serverSelectionTimeoutMS=2000)
        client.server_info()
        return client[os.getenv("DATABASE_NAME")]
    except Exception as e:
        print(f"Error: Could not connect to DB. {e}")
        return None