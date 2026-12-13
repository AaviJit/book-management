from model.books import Books
from repository.book_repository import BookRepository
from utils.schema import BookResponse, BookCreate, BookUpdate


class BookService:
    def __init__(self):
        self.repository = BookRepository()

    def get_books(self):
        books = self.repository.get_books()
        return [
            BookResponse.model_validate(book)
            for book in books
        ]

    def get_book_by_id(self, book_id):
        book = self.repository.get_book_by_id(book_id)
        return BookResponse.model_validate(book)

    def save_book(self, book: BookCreate):
        book_model = Books(**book.model_dump())
        book_model = self.repository.add_book(book_model)
        return BookResponse.model_validate(book_model)

    def update_book(self, book_id:int, book: BookUpdate):
        book_model = self.repository.update_book(book_id, book.model_dump(exclude_none=True, exclude_unset=True))
        return BookResponse.model_validate(book_model)

    def borrow_book(self, book_id:int):
        book = self.repository.borrow_book(book_id)
        return BookResponse.model_validate(book)

    def return_book(self, book_id:int):
        book = self.repository.return_book(book_id)
        return BookResponse.model_validate(book)

    def delete_book(self, book_id):
        self.repository.delete_book(book_id)
