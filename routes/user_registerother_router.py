from fastapi import APIRouter, Depends, HTTPException,Header
from validation.user_registerother_validator import user_register_type,validate_user_register
from controllers.user_registerother_controllers import add_user_to_data_base,get_user_by_token,update_userr_with_token
user_register_router = APIRouter()

@user_register_router.post("/user_register")
async def register_user(user_data:user_register_type=Depends(validate_user_register)): 
    return add_user_to_data_base(dict(user_data))

@user_register_router.get("/user_register")
async def get_user_register_noID(access_token:str=Header(...)):
    return get_user_by_token(access_token)

@user_register_router.put("/user_register")
async def update_user_register_withID(access_token:str=Header(...),user_data:user_register_type = Depends(validate_user_register)):
    return update_userr_with_token(access_token,dict(user_data))
