from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()


class multmodel(BaseModel):
      a:int
      b:int


def mult(a:int,b:int):
    return a*b

@app.post("/nagesh/multiply")
def mult_num(model:multmodel):
     return mult(model.a,model.b)

print(mult(3,14))