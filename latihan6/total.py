import pandas as pd
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017')
db = client["latihan6"]
collection = db["maintenance"]

pipeline = [
    {
        "$group": {
            "_id": {
                "$dateToString": {
                    "format": "%Y-%m",
                    "date": "$tanggal"
                }
            },
            "total_biaya": {"$sum": "$biaya"}
        }
    },
    {
        "$sort": {"_id": 1}
    }
]

result = list(collection.aggregate(pipeline))

df_aggr = pd.DataFrame(result)
df_aggr.rename(columns={"_id": "bulan"}, inplace=True)

print("\nTotal biaya per bulan:")
print(df_aggr)