import shelve
from typing import Any
from shelve import Shelf
import threading


class DatabaseManager:
    
    _instance: "DatabaseManager" = None
    
    def __new__(cls, *args, **kwargs) -> "DatabaseManager":
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        self.db: Shelf[Any] = None
        self.lock = threading.Lock()
        
    def select_db(self, name: str) -> None:
        self.db = shelve.open(name, writeback=True)
        
    def insert_one(self, data: dict) -> dict:
        try:
            size = str(len(self.db) + 1)
            with self.lock:
                self.db[size] = data
                self.db.sync()
            return data
        except Exception as e:
            print(e)
        
    def find_one(self, key: str) -> dict | None:
        return self.db.get(key)
    
    def find(self, limit: int = 10) -> list[dict]:
        data = []
        
        for i, (k, v) in enumerate(self.db.items()):
            if i == limit: break
            data.append({k: v})
        
        return data
    
    def update_one(self, where: dict, data: dict) -> dict:
        for key, value in self.db.items():
            for wk, wv in where.items():
                if wk in value and value[wk] == wv:
                    self.db[key].update(data)
                    self.db.sync()
                    return {"updated": True, "index": key}
        return {"updated": False, "status": "Not Found"}

    def update_many(self, where: dict, data: dict) -> dict:
        items = 0
        for key, value in self.db.items():
            for wk, wv in where.items():
                if wk in value and value[wk] == wv:
                    self.db[key].update(data)
                    self.db.sync()
                    items += 1
        return {"rows_affected": items}        
    
    def delete_one(self, where: dict) -> dict:
        matches = []
        
        for key, value in self.db.items():
            for wk, wv in where.items():
                if wk in value and value[wk] == wv:
                    matches.append(True)
                else:
                    matches.append(False)
            
            if all(matches):
                del self.db[key]
                self.db.sync()
                return {"deleted": True, "index": key}
            matches.clear()

        return {"deleted": False, "status": "Not Found"}
    
    def delete_many(self, where: dict = None) -> dict:
        items = 0
        
        try:
            if not where:
                items = len(self.db) 
                self.db.clear()
                self.db.sync()
                return {"deleted_items": items}

            else:
                for key, value in self.db.items():
                    for wk, wv in where.items():
                        if wk in value and value[wk] == wv:
                            del self.db[key]
                            self.db.sync()
                            items += 1
                return {"deleted_items": items}
        
        except Exception as e:
            return {"deleted_items": items, "error": repr(e)}
    
    def create_database(self, name: str) -> dict:
        try:
            shelve.open(name).close()
            return {"created": True}
        
        except Exception as e:
            return {"created": False, "error": repr(e)}
