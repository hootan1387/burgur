from mongoengine import connect
from fastapi import HTTPException
dataBase = None

def connectToDB():
    try:
        global dataBase
        dataBase = connect(
            db="toDoList",
            host="localhost",
            port=27017)
        print("Connected to database")
    except Exception as e:
        print("Error connecting to database: ", e)


