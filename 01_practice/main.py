from fastapi import FastAPI
from pydantic import BaseModel
from typing import List


app = FastAPI()

class Tea(BaseModel):
    id:int
    name:str
    origin:str

teas: List[Tea] = []
@app.get("/")
def read_root():
    return {"message":"Welcome To Chai Cloud"}

@app.get("/teas")
def return_teas():
    return teas

@app.post("/teas")
def add_tea(tea:Tea):
    teas.append(tea)
    return {"Message":"Tea Added Successfully"}

@app.put("/teas/{tea_id}")
def update_tea(tea_id:int,updated_tea:Tea):
    for index,tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = updated_tea
            return {"Message":"Tea Updated Successfully"}
    return {"Error":"Tea Not Found"}

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id:int):
    for index,tea in enumerate(teas):
        if(tea.id == tea_id):
            deleted = teas.pop(index)
            return {"Message":f" {deleted} Tea Deleted Successfully"}
    return {"Error":"Tea Not Found"}