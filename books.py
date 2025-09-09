from fastapi import FastAPI, Body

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

@app.get("/books/")
async def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book['category'].casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

@app.get("/books/{author}")
async def read_author_category_by_query(author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book['author'].casefold() == author.casefold() and book['category'].casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return


@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)

@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book['title'].casefold():
            BOOKS[i]['title'] = updated_book['title']

@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break
