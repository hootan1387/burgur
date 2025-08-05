from fastapi import APIRouter, Depends, HTTPException,Header
from validation.user_login_validator import user_login_type, validate_user_login
from controllers.user_login_controller import login_with_email_and_password


user_login_router = APIRouter()


@user_login_router.post("/login")
async def login(login_user_data: user_login_type = Depends(validate_user_login)):
    return login_with_email_and_password(dict(login_user_data))



