from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def index():
    return {"data":{"name":"Harsh raj !!"}}

@app.get("/about")
def about():
    return {"data":"I am a pre-final year B.Tech student  specializing in web development and AI."}

@app.get("/blog")
def blog():
    return {"data":"blog lisyt will be updated soon !!"}

@app.get("/blog/{id}")
def show(id:int):
    return {"data":f"this is blog number {id}"}