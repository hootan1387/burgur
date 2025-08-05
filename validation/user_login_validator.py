from pydantic import BaseModel, EmailStr, constr
from fastapi import HTTPException,Form

class user_login_type(BaseModel):
    email: EmailStr
    password: constr(min_length=8, max_length=16) #type: ignore


def validate_user_login(
        email: str = Form(...),
        password: str = Form(...),
):
    try:
        return user_login_type(email=email, password=password)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))