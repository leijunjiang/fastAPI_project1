from fastapi import FastAPI

app = FastAPI()

BOOKS = [
    {'id': 1, 'title': 'Python Programming', 'author': 'Author One', 'category': 'science'},
    {'id': 2, 'title': 'Ruby Programming', 'author': 'Author Two', 'category': 'science'},
    {'id': 3, 'title': 'France history', 'author': 'Author Three', 'category': 'history'},
    {'id': 4, 'title': 'China history', 'author': 'Author Four', 'category': 'history'},
    {'id': 5, 'title': 'Japan history', 'author': 'Author Five', 'category': 'history'},
    {'id': 6, 'title': 'Spain history', 'author': 'Author Six', 'category': 'history'},
]
@app.get("/books")
async def read_all_books():
    return BOOKS

@app.get("/books/mybooks")
async def read_mybooks():
    return {'book_title': 'My favorite Book!'}

@app.get("/books/{book_title}")
async def read_all_book(book_title: str):
    for book in BOOKS:
        if book['title'].casefold() == book_title.casefold():
            return book
