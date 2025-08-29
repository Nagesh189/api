from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

@app.get("/nagesh/add")

def add(a:int,b:int):
    return a+b

class submodel(BaseModel):
      a:int
      b:int


def sub(a:int,b:int):
    return a-b

@app.post("/nagesh/sub")
def sub_num(model:submodel):
     return sub(model.a,model.b)

print(add(3,14))