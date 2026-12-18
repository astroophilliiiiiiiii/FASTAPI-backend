from fastapi import FastAPI , Depends
from pydantic import BaseModel # for req body data validation !! 
from typing import Optional , List
from database import SessionLocal
from models import TodoModel # table we made 
from sqlalchemy.orm import Session
from database import engine

# uvicorn main:app --reload

app = FastAPI()

TodoModel.metadata.create_all(bind=engine) # creates the table in the db ( by making the connection to the db )

class TodoBase(BaseModel):
    title : str
    description : Optional[str] = None
    completed:bool = False 

class TodoResponse(TodoBase):
    id:int  # id also needs to be sent in the response 

    class Config:
        orm_mode = True  #  ki db se jaisa v data aayega vo .name ese krke access kr paaye 

def get_db():
    db = SessionLocal()
    try:
        yield db    # value ko bahar bhejo aur function ko temporarily pause kar do.
    finally:
        db.close()


@app.get("/todos" , response_model=List[TodoResponse] )
def get_todos( db:Session = Depends(get_db) ):
    todos = db.query(TodoModel).all()
    return todos 
# database se data laane ke liyee -- TodoModel use 
# http request pe json vgeraa ke liyee -- TodoBase 


# .first lgaane ke baad hi  actual sql-query execute hoti h vrna bs simple query ready hoti h not executes 
@app.get("/todos/{todo_id}" , response_model=TodoResponse  )
def get_todo( todo_id : int , db:Session = Depends(get_db) ):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id ).first()
    return todo

# Fastapi ne incoming json = pydantic object ( for validation )
# db ko chahiye TodoModel 
@app.post("/todos" , response_model =TodoResponse)
def get_todo( todo : TodoBase  , db:Session = Depends(get_db) ):
    new_todo = TodoModel(title=todo.title , description=todo.description , completed=todo.completed) # JSON jo aayya usko dict bnaane ke liye 
    db.add(new_todo) # in memory 
    db.commit()   # in db 
    db.refresh( new_todo ) # new properties like id that will be created -- all the updated properties comes back to this object 
    return new_todo # pydantic object sent jo json mein hojayega over http 


@app.delete("/todos/{todo_id}" , response_model = TodoResponse)
def get_todo( todo_id : int , db:Session = Depends(get_db) ):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id ).first()
    db.delete(todo)
    db.commit() # to actually apply it in the db 
    return todo


@app.put("/todos/{todo_id}")
def get_todo( todo_id : int , req : TodoBase ):
    for i , todo in enumerate( todos) :
        if todo['id'] == todo_id:
            todos[i] = req.dict()    
            return {"message":"Todo updated sucessfullyy "} 
    return {"error":"Todo not found "}

