import logging

from fastapi import FastAPI, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator, model_validator

app = FastAPI(
    title="Book Management API",
    description="A production-ready Book Management API",
    version="1.0.0",
)

logger = logging.getLogger(__name__)


class BookNotFoundException(Exception):
    pass


class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    author: str = Field(min_length=1, max_length=100)
    published_year: int = Field(ge=-3000, le=2100)

    @field_validator("title", "author", mode="before")
    @classmethod
    def clean_text(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value


class BookReplace(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    author: str = Field(min_length=1, max_length=100)
    published_year: int = Field(ge=-3000, le=2100)

    @field_validator("title", "author", mode="before")
    @classmethod
    def clean_text(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value


class BookPatch(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    author: str | None = Field(default=None, min_length=1, max_length=100)
    published_year: int | None = Field(default=None, ge=-3000, le=2100)

    @field_validator("title", "author", "published_year", mode="before")
    @classmethod
    def validate_non_null_and_clean_text(cls, value):
        if value is None:
            raise ValueError("This field cannot be null")
        if isinstance(value, str):
            return value.strip()
        return value

    @model_validator(mode="after")
    def validate_one_field(self):
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")
        return self


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    published_year: int


@app.exception_handler(BookNotFoundException)
async def book_not_found_handler(request: Request, exc: BookNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": "Book not found",
            "error_code": "BOOK_NOT_FOUND",
        },
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    logger.exception("Unhandled exeption occured")

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal server error",
            "error_code": "INTERNAL_SERVER_ERROR",
        },
    )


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
    book = None

    if book is None:
        raise BookNotFoundException()

    return book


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


@app.put("/api/v1/books/{book_id}")
def update_book(book_id: int, book: BookReplace):
    book_data = book.model_dump()

    return {"book_id": book_id, "updated_book": book_data}


@app.patch("/api/v1/books/{book_id}")
def patch_book(book_id: int, book: BookPatch):
    book_data = book.model_dump(exclude_unset=True)

    return {"book_id": book_id, "updated_book": book_data}
