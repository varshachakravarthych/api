from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
  1: {"name" : "Kalyan", "age": 40},
  2: {"name" : "Varsha", "age" : 34},
  3: {"name" : "Addhritramm", "age": 8},
  4: {"name" : "Aadya", "age": 8}
}

class User(BaseModel):
  name:str
  age:int

@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id:int, user:User):
  if user_id in user_db:
    user_db[user_id] = user.dict()
    return {"message" : "User updated successfully", "user" : user_db[user_id]}
  else:
    return {"message" : "User not found"}


print(user_db)

@app.delete("/user_db/data/v1/delete/{user_id}")  
def delete_user(user_id:int):
  if user_id  in user_db:
    del user_db[user_id]
    return{"message":"user delted succesfully"}
  else:
    return{"message":"User not deleted"}
  