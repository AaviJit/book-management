from fastapi import FastAPI
from database import base, engine
from model.books import Books
from routers.book_controller import router as book_router


base.metadata.create_all(bind=engine)
app = FastAPI(title="Expense manager")
app.include_router(book_router)
