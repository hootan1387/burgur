from models.user_model import User
from fastapi import HTTPException
from jose import jwt

def login_with_email_and_password(user_data):
    founded_user = User.objects(email = user_data['email']).as_pymongo()[0]
    if founded_user :
        if founded_user["password"] == user_data['password']:
            return create_access_token(founded_user)
        else:
            raise HTTPException(status_code=401, detail="Incorrect password")
    else:
        raise HTTPException(status_code=404, detail="User not found")
    
def create_access_token(user_data):
    user_data["_id"] = str(user_data["_id"])
    jwt_token = jwt.encode(user_data,algorithm="HS256",key="secret")
    return {"access_token": jwt_token}


    