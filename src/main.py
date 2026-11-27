from fastapi import FastAPI

app = FastAPI(
    title="Book Management api",
    description="A producton ready book management api",
    version="1.0.0",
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
