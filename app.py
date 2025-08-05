from fastapi import FastAPI
from init.initDataBase import connectToDB
from init.set_routers import set_routers

ToDoListApp = FastAPI(
    title="ToDoListApp",
    description="A simple ToDoList App",
    version="0.1.0"
)

connectToDB()
set_routers(ToDoListApp)

