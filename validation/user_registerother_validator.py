from pydantic import BaseModel, EmailStr, constr, conint
from fastapi import Form, HTTPException

class user_register_type(BaseModel):
    first_name: constr(min_length=2, max_length=50) #type: ignore
    last_name: constr(min_length=2, max_length=50) #type: ignore
    email: EmailStr
    password: constr(min_length=8, max_length=16) #type: ignore
    confirm_password: constr(min_length=8, max_length=16) #type: ignore

def validate_user_register(
        first_name:str=Form(...),
        last_name: str=Form(...),
        email: str=Form(...),
        password: str=Form(...),
        confirm_password: str=Form(...),
):
    try:
        return user_register_type(first_name=first_name, last_name=last_name, email=email, password=password, confirm_password=confirm_password)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))