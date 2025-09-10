from tkinter.filedialog import FileDialog

from fastapi import FastAPI, Body
from pydantic import BaseModel, Field
from typing import Optional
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
    id: Optional[int] = Field(description='ID is not needed on create', default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=-1, lt=6)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new book",
                "author": "codingdwithme",
                "description": "A new book",
                "rating": 5,
            }
        }
    }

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

@app.get("/books/{book_id}")
async def read_book(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            return book

@app.get("/books/")
async def read_book_by_rating(book_rating: int):
    books = [book for book in BOOKS if book.rating == book_rating]
    return books
@app.post("/create_book")
async def create_books(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))


def find_book_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book
