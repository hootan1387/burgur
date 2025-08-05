from models.todo_model import Todo
from fastapi import HTTPException
from jose import jwt
from bson.objectid import ObjectId

def add_todo_to_data_base(todo_data,token):
    try:
        decoded_token = jwt.decode(token,algorithms="HS256",key="secret")
        created_todo = Todo(title = todo_data['title'], description = todo_data['description'], status = todo_data['status'], owner_id = decoded_token['_id']).save()
        return {'status':"success", 'message':f'todo with title {created_todo['title']} '}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
def get_todo_from_data_base(token):
    try:
        decode_token = jwt.decode(token, algorithms='HS256', key='secret')
        finded_todo = list(Todo.objects(owner_id=decode_token['_id']).as_pymongo())
        for i in finded_todo:
            i["_id"] = str(i['_id'])
        if finded_todo:
            return {'status':'success','message': finded_todo}
        else:
            raise HTTPException(status_code=404,detail={"status":"fail", 'deatil':'todo not found'})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
def update_todo_from_data_base(token,todo_data):
    try:
        decoded_token = jwt.decode(token, algorithms='HS256',key = 'secret')
        updated_todo = Todo.objects(id = todo_data['to_change_id']).update(title = todo_data['title'], description = todo_data['description'], status = todo_data['status'], owner_id = decoded_token['_id'])
        return {'status':'success', 'message':f'to do updated to {todo_data['title']}'}
    except Exception as e :
        raise HTTPException(status_code=500, detail=str(e))
    
def delete_todo_from_data_base(token,todo_id):
    try:
        decoded_token = jwt.decode(token,algorithms='HS256', key='secret')
        finded_todo = list(Todo.objects(id=todo_id , owner_id=decoded_token['_id']).as_pymongo())[0]
        finded_todo['_id'] = str(finded_todo['_id'])
        if finded_todo['owner_id'] == decoded_token['_id']:
            deleted_todo = Todo.objects(id = todo_id).delete()
            return {"status":'success', 'message':f'todo deleted'}
        else:
            raise HTTPException(status_code=500, detail='an error acured with token')
    except Exception as e :
        raise HTTPException (status_code=500, detail=str(e))
