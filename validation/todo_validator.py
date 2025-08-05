from pydantic import BaseModel,EmailStr,conint,constr
from fastapi import Form,HTTPException

class todo_type(BaseModel):
    title: constr(min_length=1,max_length=999) #type:ignore
    description : constr(min_length=1,max_length=9000) #type: ignore
    status : bool #type: ignore
    owner_id: str


def todo_validate(
        title: str=Form(...),
        description: str=Form(...)
):
    try:
        return todo_type(title=title,description=description, status=False, owner_id='')
    except Exception as e :
        raise HTTPException(status_code=400,detail=str(e))
    
class todo_update_model(BaseModel):
    title: constr(min_length=1,max_length=999) #type:ignore
    description : constr(min_length=1,max_length=9000) #type: ignore
    status : bool #type: ignore
    owner_id: str
    to_change_id:str

def todo_update_validate(
        title:str=Form(...),
        description:str=Form(...),
        status:bool=Form(...),
        to_change_id:str=Form(...)
):
    try:
        return todo_update_model(title=title,description=description,status=status,to_change_id=to_change_id, owner_id='')
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
class todo_id_type(BaseModel):
    todo_id:str

def todo_id_validate(
        todo_id:str=Form(...)
):
    try:
        return todo_id_type(todo_id=todo_id)
    except Exception as e :
        raise HTTPException(status_code=400, detail=e)