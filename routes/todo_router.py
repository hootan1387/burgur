from fastapi import APIRouter,HTTPException,Depends,Header
from validation.todo_validator import todo_type, todo_validate,todo_update_model,todo_update_validate, todo_id_type, todo_id_validate
from controllers.todo_controler import add_todo_to_data_base,get_todo_from_data_base,update_todo_from_data_base,delete_todo_from_data_base
from bson.objectid import ObjectId
todo_router = APIRouter()

@todo_router.post('/todo')
def add_todo (todo_data:todo_type = Depends(todo_validate),access_token:str=Header(...)):
    return add_todo_to_data_base(dict(todo_data),access_token)

@todo_router.get('/todo')
def get_todo (access_token:str=Header(...)):
    return get_todo_from_data_base(access_token)

@todo_router.put('/todo')
def update_todo (access_token:str=Header(...),todo_data:todo_update_model = Depends(todo_update_validate)):
    return update_todo_from_data_base(access_token,dict(todo_data))

@todo_router.delete('/todo')
def delete_todo(access_token:str=Header(...), todo_id:todo_id_type = Depends(todo_id_validate)):
    return delete_todo_from_data_base(access_token,todo_id)