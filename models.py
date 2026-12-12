from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Reader(Base):
    __tablename__ = "readers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    borrowed_books = relationship("Book", back_populates="borrowed_by")

    def __repr__(self):
        return f"<Reader(id={self.id}, full_name='{self.full_name}', email='{self.email}')>"


class Book(Base):
    __tablename__ = "library_books"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    author = Column(String(120), nullable=False)
    published_year = Column(Integer, nullable=True)
    is_available = Column(Boolean, default=True, nullable=False)
    page_count = Column(Integer, nullable=True)
    isbn = Column(String(20), nullable=True, unique=True)
    borrowed_by_id = Column(Integer, ForeignKey("readers.id"), nullable=True)
    borrowed_by = relationship("Reader", back_populates="borrowed_books")

    def __repr__(self):
        return f"<Book(id={self.id}, title='{self.title}', isbn='{self.isbn}')>"