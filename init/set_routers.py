from routes.user_registerother_router import user_register_router
from routes.user_login_router import user_login_router
from routes.todo_router import todo_router

def set_routers(app):
    app.include_router(user_register_router)  
    app.include_router(user_login_router)
    app.include_router(todo_router)

