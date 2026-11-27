from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(
    title="Book Management api",
    description="A production ready book management api",
    version="1.0.0",
)


class BookCreate(BaseModel):
    title: str
    author: str
    published_year: int


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    published_year: int


@app.get("/")
def root():
    return {"message": "Welcome to Book management API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/about")
def about():
    return {
        "name": "Book Management API",
        "description": "A production-ready book management api",
        "version": "1.0.0",
    }


@app.get("/api/v1/books/{book_id}")
def get_book(book_id: int):
    return {"book_id": book_id}


@app.get("/api/v1/books")
def get_books(
    page: int = Query(default=1, gt=0), limit: int = Query(default=10, gt=0, le=100)
):
    return {"page": page, "limit": limit}


@app.post("/api/v1/books", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate):
    return {
        "id": 1,
        "title": book.title,
        "author": book.author,
        "published_year": book.published_year,
    }
