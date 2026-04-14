from fastapi import FastAPI,status
from pydantic import BaseModel
from fastapi import HTTPException

books=[
    {"id":1,"title":"book1","author":"author1"},


     {
        "id":2,
        "title":"book2",
        "author":"author2"
     },
     {
        "id":3,
        "title":"book3",
        "author":"author3"
     }
]
app = FastAPI()
#to fetch book by get method
@app.get("/book")
def get_book():
    return books
   
#from get we are fetching all data
#now we want to add some data to the data inside books list so we will use post method to add data to the list
#===
#lets find book using id using path paramer=ter
@app.get("/book/{book_id}")#get to fetch data
def get_book(book_id: int):#book_id is path parameter which we have defined in the URL and it will be used to get the value from the URL and use it in the function to find the book with that id and return it in the response.
    for book in books:
        if book["id"]==book_id:
            return book
        # #import exception and status code to handle the error when book is not found
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")
#===================================================
class Book(BaseModel):


    id: int
    title: str
    author: str
    publish_date: str
@app.post("/book")
def create_book(book: Book):#Book is oydantic class which we have created to define the structure of the data we want to receive in the request body and it will be automatically converted to a Book object by FastAPI and we can use it in the function to get the values and use it in the response.
    new_book=book.model_dump()#we are converting the book object to a dictionary using model_dump() method and then we are appending it to the books list.
    books.append(bew_book)
    return {"message": "Book created successfully", "book": bew_book}
#we are returning a message and the book that we have created in the response.


###now if we want to update the book using put method then we can do it like this
class Bookupdate(BaseModel):


    id: int
    title: str
    author: str
    publish_date: str
@app.put("/book/{book_id}")
def update_book(book_id: int, book_update: Bookupdate):#we are passing the book_id as path parameter and the book object in the request body and it will be automatically converted to a Book object by FastAPI and we can use it in the function to get the values and use it in the response.
    for book in books:
        if book["id"]==book_id:
            book["title"]=book_update.title
            book["author"]=book_update.author
            book["publish_date"]=book_update.publish_date
            return {"message": "Book updated successfully", "book": book}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
####
#===================================================
#now turn of delete book using delete method
@app.delete("/book/{book_id}")
def delete_book(book_id: int):#we are passing the book_id as path parameter and it will be used to find the book with that id and delete it from the books list and return a message in the response.
    for book in books:
        if book["id"]==book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    