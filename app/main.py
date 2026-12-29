from fastapi import FastAPI, status, HTTPException # fastapi is the Python package from FastAPI class

from app.routes.employee_routes import router as employee_router

from app.routes.auth_routes import auth_router

app = FastAPI() # we're creating an object of the FastAPI class. This object represents our backend application.

app.include_router(employee_router) # this is to connect routers to main app

app.include_router(auth_router)

@app.get("/") # This is a decorator. It tells FastAPI - "When someone sends an HTTP GET request to /, execute the function immediately below."
def home(): # This is a normal Python function.
    return {"message": "Welcome to Employee Management System"}