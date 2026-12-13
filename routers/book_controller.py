from fastapi import APIRouter, status

from service.book_service import BookService
from utils.schema import BookCreate, BookUpdate

router = APIRouter(prefix="/books", tags=["book"])


@router.get("", status_code=status.HTTP_200_OK)
def get_books():
    service = BookService()
    return service.get_books()

@router.post("", status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate):
    service = BookService()
    return service.save_book(book)

@router.patch("/{book_id}", status_code=status.HTTP_200_OK)
def update_book(book_id: int, book: BookUpdate):
    service = BookService()
    return service.update_book(book_id, book)

@router.patch("/{book_id}/borrow", status_code=status.HTTP_200_OK)
def borrow_book(book_id: int):
    service = BookService()
    return service.borrow_book(book_id)

@router.patch("/{book_id}/return", status_code=status.HTTP_200_OK)
def return_book(book_id: int):
    service = BookService()
    return service.return_book(book_id)

@router.get("/{book_id}", status_code=status.HTTP_200_OK)
def get_book_by_id(book_id: int):
    service = BookService()
    return service.get_book_by_id(book_id)

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int):
    service = BookService()
    service.delete_book(book_id)