from fastapi import FastAPI,Depends,status,Response,HTTPException
from .schemas import Blog
from . import schemas
from . import models
from .database import engine,SessionLocal
from sqlalchemy.orm import Session
from typing import List
from passlib.context import CryptContext


app=FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/blog",status_code=status.HTTP_201_CREATED,tags=["Blogs"])
def create_blog(blog:Blog,db:Session=Depends(get_db)):
    new_blog=models.Blog(title=blog.title,body=blog.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@app.get("/blog",response_model=List[schemas.ShowBlog],tags=["Blogs"])
def all_blogs(db:Session=Depends(get_db)):
    blogs=db.query(models.Blog).all()
    return blogs

@app.get("/blog/{id}",status_code=status.HTTP_200_OK,response_model=schemas.ShowBlog,tags=["Blogs"])
def show(id:int,response:Response,db:Session=Depends(get_db)):
    blog=db.query(models.Blog).filter(models.Blog.id==id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} is not available")
        #response.status_code=status.HTTP_404_NOT_FOUND
        #return {"detail":f"Blog with the id {id} is not available"}
    return blog

@app.delete("/blog/{id}",status_code=status.HTTP_204_NO_CONTENT,tags=["Blogs"])
def delete_blog(id:int,db:Session=Depends(get_db)):
    blog=db.query(models.Blog).filter(models.Blog.id==id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} is not available")
    blog.delete(synchronize_session=False)
    db.commit()
    return {"detail":f"Blog with the id {id} has been deleted successfully"}

@app.put("/blog/{id}",status_code=status.HTTP_202_ACCEPTED,tags=["Blogs"])
def update_blog(id:int,blog:Blog,db:Session=Depends(get_db)):
    blog_query=db.query(models.Blog).filter(models.Blog.id==id)
    if not blog_query.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} is not available")
    blog_query.update({'title':blog.title,'body':blog.body},synchronize_session=False)
    db.commit()
    return blog_query.first()

pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")
def get_hashed(password:str):
    return pwd_ctx.hash(password)

@app.post("/user",status_code=status.HTTP_201_CREATED,response_model=schemas.ShowUser,tags=["Users"])
def create_user(user:schemas.User,db:Session=Depends(get_db)):
    hashed_password=get_hashed(user.password)
    new_user=models.User(name=user.name,email=user.email,password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/user/{id}",status_code=status.HTTP_200_OK,response_model=schemas.ShowUser,tags=["Users"])
def show_user(id:int,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User with the id {id} is not available")
    return user



