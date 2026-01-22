from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/").prostack.details

app = FastAPI()

def data(username: str):
    return client.find_one({"name":username})
def alldata():
    return list(client.find())

@app.get("/")
def read_root():
    return{"message": "Hello All! Wecome to API development using FastAPI"}



@app.get("/details")
def read():
    return{"details": alldata()}

class details(BaseModel):
    name: str
    age: int
    role: str
    city: str
     

@app.post("/details")
def create(item: details):
    if data(item.name):
        raise HTTPException(status_code=400, detail="Name already exists")
    payload = {
        "name": item.name,
        "age": item.age,
        "role": item.role,
        "city": item.city
    }
    try:



        
        client.insert_one(payload)                   
        return {"message": "Details added successfully", "item": data(item.name)}
    except:
        raise HTTPException(status_code=500, detail="An error occurred while adding details") 
  
@app.put("/details/update/{name}")
def update(name: str, item: details):
    payload = {
        "name": item.name,
        "age": item.age,
        "role": item.role,
        "city": item.city
    }
    result = client.update_one({"name": name}, {"$set": payload})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Details updated successfully", "item": details()}

@app.get("/details/{name}")
def read_item(name: str):
    item = data(name)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item": item}

@app.delete("/details/delete/{name}")
def delete(name: str):
    result = client.delete_one({"name": name})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Details deleted successfully"}


    




