import pandas as pd
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017')
db = client["latihan6"]
collection = db["maintenance"]

result = collection.update_many(
    {
        "$or": [
            {"mesin": "CNC-01"},
            {"biaya": 1200000}
        ]
    },
    {
        "$set": {"teknisi": "Dewi"}
    }
)
print(f"Jumlah data terupdate: {result.modified_count}")
