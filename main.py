import aiohttp
from db_manager import DatabaseManager
import asyncio
import json
import threading
import requests


db = DatabaseManager()
db.create_database("roles")
db.select_db("db")

async def main():
    async with aiohttp.ClientSession("http://dragonball-api.com/api/") as session:
        for i in range(1, 11):
            async with session.get(f"characters/{i}") as response:
                db.insert_one(await response.json(encoding="utf-8"))

def api_request_goky():
    for i in range(1, 11):
        response = requests.get(f"http://dragonball-api.com/api/characters/{i}")
        db.insert_one(response.json())

def api_request_naruto():
    for i in range(1, 11):
        response = requests.get(f"https://dattebayo-api.onrender.com/characters/{i}")
        db.insert_one(response.json())


#print(db.delete_one({"name": "Brandon"}))
#print(db.delete_many())

#asyncio.run(main())

#print(json.dumps(db.find(limit=20), indent=2))

thread1 = threading.Thread(target=api_request_goky)
thread2 = threading.Thread(target=api_request_naruto)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

#print(db.find_one("0"))
#print(json.dumps(db.find(limit=40), indent=2))
