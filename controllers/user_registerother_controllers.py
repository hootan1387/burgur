from models.user_model import User
from fastapi import HTTPException
from jose import jwt

def add_user_to_data_base(user_data):
    try :
        created_user = User(first_name=user_data["first_name"], last_name=user_data["last_name"], email=user_data["email"], password=user_data["password"]).save()
        return {"status":"success", "msg":f"user {created_user["first_name"]} created"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
def get_user_by_token(token):
        try:
            decoded_token = jwt.decode(token, algorithms="HS256", key="secret")
            founded_user = list(User.objects(id = decoded_token['_id']).as_pymongo())[0]
            founded_user['_id'] = str(founded_user['_id'])
            return {"status":"success","message":founded_user}
        except Exception as e:
             raise HTTPException(status_code=500, detail=str(e))

def update_userr_with_token(token,new_user_data):
        decoded_token = jwt.decode(token,algorithms="HS256",key="secret")
        decoded_user_id = decoded_token["_id"]
        
        updated_user_data = User.objects(id = decoded_user_id).update(first_name=new_user_data['first_name'],last_name=new_user_data['last_name'],email=new_user_data['email'],password=new_user_data['password'])
        
        return {"status":"success","message":f"user {updated_user_data} updated"}
