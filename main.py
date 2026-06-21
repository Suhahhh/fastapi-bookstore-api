from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
class BookCreate(BaseModel):
    title: str
    author: str
    price: float
books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John Doe",
        "price": 499
    },
    {
        "id": 2,
        "title": "FastAPI Guide",
        "author": "Jane Smith",
        "price": 699
    }
]

@app.get("/")
def home():
    return {
        "message": "Welcome to Bookstore API"
    }
@app.get("/books")
def get_books():
    return books

@app.get("/books/{book_id}")
def get_book(book_id: int):

    for book in books:

        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

@app.post("/books", status_code=201)
def create_book(book: BookCreate):

    new_book = {
        "id": len(books) + 1,
        "title": book.title,
        "author": book.author,
        "price": book.price
    }

    books.append(new_book)

    return new_book

@app.put("/books/{book_id}")
def update_book(
    book_id: int,
    updated_book: BookCreate
):

    for book in books:

        if book["id"] == book_id:

            book["title"] = updated_book.title
            book["author"] = updated_book.author
            book["price"] = updated_book.price

            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

@app.delete("/books/{book_id}")
def delete_book(book_id: int):

    for book in books:

        if book["id"] == book_id:

            books.remove(book)

            return {
                "message": "Book deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

@app.get("/search")
def search_books(
    q: str,
    limit: int = 10
):

    results = []

    for book in books:

        if q.lower() in book["title"].lower():

            results.append(book)

    return results[:limit]