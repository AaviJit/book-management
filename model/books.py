from sqlalchemy import Column, Integer, String

from database import base

class Books(base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    author = Column(String(100), nullable=False)
    count = Column(Integer, default=0)
    status = Column(String(100), nullable=False)
