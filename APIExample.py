from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/bhagwat/joshi")
def add(a:int,b:int):
    return(a+b)

class subtractmodel(BaseModel):
    a:int
    b:int


def subtract(a:int, b:int):
    return(a-b)

@app.post("/subtract")
def subtract_numbers(model: subtractmodel):
    return (model.a-model.b)

user_db = {
    1: {"name": "bhagwat", "age": 40},
    2: {"name": "eva", "age": 35},
    3: {"name": "kopal", "age": 15}
}

class User(BaseModel):
    name: str
    age: int

@app.put("/user/update/{user_id}")
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id] = user
        print(user_db)
        return {"message": "User details updated successfully", "user": user_db[user_id]}
    else:
        return {"message": "User not found"}


@app.delete("/user/delete/{user_id}")
def user_delete(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found"}