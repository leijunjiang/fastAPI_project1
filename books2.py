from fastapi import FastAPI, Body
from pydantic import BaseModel

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int

    def __init__(self, id: int, title: str, author: str, description: str, rating: int):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating

class BookRequest(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int

BOOKS = [
    Book(1, 'Computer Science Pro', 'CodingwithRuby', 'A very nice book', 5),
    Book(2, 'Be fast with FastAPI', 'CodingwithRuby', 'A very great book', 5),
    Book(3, 'Master Endpoints', 'CodingwithRuby', 'A very awesome book', 5),
    Book(4, 'HP1', 'CodingwithRuby', 'A very nice book', 5),
    Book(5, 'HP2', 'CodingwithRuby', 'A very nice book', 5),
    Book(6, 'HP3', 'CodingwithRuby', 'A very nice book', 5),

]

@app.get("/books")
async def get_books():
    return BOOKS
@app.post("/create_book")
async def create_books(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(new_book)
