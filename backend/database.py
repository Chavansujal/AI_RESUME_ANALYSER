from pymongo import MongoClient

client = MongoClient("mongodb+srv://ourtalksDB:<db_password>@cluster0.osothtt.mongodb.net/")

db = client["resume_analyzer"]

collection = db["analysis"]