from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def index():
    return {"data":{"name":"Harsh raj !!"}}

@app.get("/about")
def about():
    return {"data":"I am a pre-final year B.Tech student  specializing in web development and AI."}