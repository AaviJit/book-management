from database import session_local
from model.books import Books
from utils.schema import BookStatus


class BookRepository:
    def __init__(self):
        self.connection = session_local()

    def add_book(self, book: Books):
        self.connection.add(book)
        self.connection.commit()
        self.connection.refresh(book)
        return book

    def update_book(self, book_id: int, book_data: dict):
        book =self.connection.query(Books).filter(Books.id == book_id).first()
        if book is None:
            raise ValueError("Book not found")

        for key, value in book_data.items():
            setattr(book, key, value)
        self.connection.commit()
        self.connection.refresh(book)
        return book

    def get_book_by_id(self, book_id: int) -> Books:
        book = self.connection.query(Books).filter(Books.id == book_id).first()
        if book is None:
            raise ValueError("Book not found with id")
        return book

    def get_books(self):
        books = self.connection.query(Books).all()
        return books

    def borrow_book(self, book_id: int):
        book = self.connection.query(Books).filter(Books.id == book_id).first()
        if book is None:
            raise ValueError("Book not found")

        if book.count > 0:
            book.count -= 1
            if book.count == 0:
                book.status = BookStatus.NOT_AVAILABLE
            self.connection.commit()
            self.connection.refresh(book)
        else:
            raise ValueError("Book not available to currently")
        return book

    def return_book(self, book_id: int):
        book = self.connection.query(Books).filter(Books.id == book_id).first()
        if book is None:
            raise ValueError("Book not found")

        book.count += 1
        book.status = BookStatus.AVAILABLE
        self.connection.commit()
        self.connection.refresh(book)
        return book

    def delete_book(self, book_id: int):
        book = self.connection.query(Books).filter(Books.id == book_id).first()
        if book is None:
            raise ValueError("Book not found to delete")
        self.connection.delete(book)
        self.connection.commit()