import pandas as pd
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017')
db = client["latihan6"]
collection = db["maintenance"]

data = list(collection.find({"biaya": {"$gt": 1000000}}, {"_id": 0}))

df = pd.DataFrame(data)

print("Data biaya > 1.000.000:")
print(df)