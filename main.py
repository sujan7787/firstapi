from fastapi import FastAPI
from typing import Optional
app = FastAPI()
@app.get("/")
def read_root():
    return {"Hello": "boy"}
#now get
@app.get("/greet")    
def greet():
    return {"message": "Hello, welcome to FastAPI!"}

     
# from fastapi import FastAPI

# app = FastAPI()#creating an instance of the FastAPI class
# @app.get("/")#decorator to define a route for the root URL ("/") and specify that it will handle GET requests
# def read_root():#function that will be called when a GET request is made to the root URL
#     return {"Hello": "World"}#returning a JSON response with a key "Hello" and value "World"
# #go to terminal and run the command: uvicorn main:app --reload to start the server and test the API by navigating to http://    
# #localhost:8000/ in a web browser or using a tool like curl or Postman. You should
# #see the JSON response {"Hello": "World"}.
# #if we do hello son and refresh it willnot work for that we need to stop the server and run the command: uvicorn main:app --reload again to start the server with the new changes.
#we need put greet at last as /greet will be treated as a path parameter if we put it before the root path. So we need to put it at last to avoid any conflicts with the root path.
#23;35 swagger api yt...
#path and query parameter


# ###
# @app.get("/greet")
# def greet():
#     return {"message": "Hello, welcome to FastAPI!"}
# # 
##path and queryparameter in noob way it is used to get the data from the user and use it in the response.
#-=============================
#real code second one...
# @app.get("/greet/{name}")#  name is path parameter in curly bracket itis a path parameter which is a variable that can be passed in the URL and it will be used in the function to get the value and use it in the response.
# def greet(name: str):#if i write int it will give an error because it is a string and not an integer so we need to specify the type of the parameter as string.
#     return {"message": f"Hello, {name}! Welcome to FastAPI!"}
# #now query parameter example by adding age int in above code
#-================================================
# @app.get("/greet/{name}")
# def greet(name: str, age: int):#i have imported typing as optional nage: optional[int] = None: try it out one time what it will give#age is a query parameter which is passed in the URL after the path parameter and it is used 0to get the value and use it in the response.
#     print("new vwersion running")
#     return {"message": f"Hello, {name}! You are {age} years old. Welcome to FastAPI!"}
#===================================================
#🧠 Important concept (VERY IMPORTANT)
# ❌ You CANNOT do this:
# @app.get("/greet/{name}")
# def f1(...)

# @app.get("/greet/{name}")
# def f2(...)

# 👉 Same path = conflict
# 👉 First one wins



@app.get("/greet/")
def greet(name: str, age: Optional[int] = None):#i have imported typing as optional nage: optional[int] = None: try it out one time what it will give#age is a query parameter which is passed in the URL after the path parameter and it is used 0to get the value and use it in the response.
    
    return {"message": f"Hello, {name}! You are {age} years old. Welcome to FastAPI!"}
#we are passing all as query parameter because we have not defined any path parameter in the URL so all the parameters will be treated as query parameters and we can pass them in the URL like this: http://localhost:8000/greet/?name=sonu&age=25


#===============================
#hhtp post in noob way is that we can send data in the request body and use it in the response. For that we need to import BaseModel from pydantic and create a class to define the structure of the data we want to receive in the request body.
#to send some data to server to store in database in that case to store in data base we have to use post method
#request body in noob way is that we can send data in the request body and use it in the response. For that we need to import BaseModel from pydantic and create a class to define the structure of the data we want to receive in the request body.
from pydantic import BaseModel
class User(BaseModel):
    name: str
    age: int
    roll:int
@app.post("/create_users")
def create_user(user: User):#we are passing the user object in the request body and it will be automatically converted to a User object by FastAPI and we can use it in the function to get the values and use it in the response.
   return{
    "name": user.name,
    "age": user.age,
    "roll": user.roll
   }