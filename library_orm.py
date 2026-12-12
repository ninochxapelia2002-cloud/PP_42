from sqlalchemy import Boolean, Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "postgresql+psycopg2://postgres:NinoNino@localhost:5432/postgres"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Book(Base):
    __tablename__ = "library_books"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    author = Column(String(120), nullable=False)
    published_year = Column(Integer, nullable=True)
    is_available = Column(Boolean, default=True, nullable=False)

    def __repr__(self):
        return (
            f"<Book(id={self.id}, title='{self.title}', "
            f"author='{self.author}', year={self.published_year}, "
            f"available={self.is_available})>"
        )


Base.metadata.create_all(engine)


def add_book(title: str, author: str, published_year: int | None = None):
    with SessionLocal() as session:
        book = Book(title=title, author=author, published_year=published_year)
        session.add(book)
        session.commit()
        session.refresh(book)
        print(f"დაემატა წიგნი: {book}")
        return book


def get_all_books():
    with SessionLocal() as session:
        return session.query(Book).order_by(Book.id).all()


def get_available_books():
    with SessionLocal() as session:
        return session.query(Book).filter(Book.is_available.is_(True)).order_by(Book.id).all()


def find_books_by_author(author: str):
    with SessionLocal() as session:
        return session.query(Book).filter(Book.author.ilike(f"%{author}%")).order_by(Book.id).all()


def borrow_book(book_id: int):
    with SessionLocal() as session:
        book = session.get(Book, book_id)
        if not book:
            print(f"წიგნი ID={book_id} ვერ მოიძებნა.")
            return None
        book.is_available = False
        session.commit()
        session.refresh(book)
        print(f"წიგნი გაიცა (is_available=False): {book}")
        return book


def delete_book(book_id: int):
    with SessionLocal() as session:
        book = session.get(Book, book_id)
        if not book:
            print(f"წიგნი ID={book_id} ვერ მოიძებნა, წაშლა ვერ შესრულდა.")
            return False
        session.delete(book)
        session.commit()
        print(f"წიგნი ID={book_id} წაიშალა ბაზიდან.")
        return True


if __name__ == "__main__":
    add_book("1984", "George Orwell", 1949)
    add_book("Animal Farm", "George Orwell", 1945)
    add_book("Clean Code", "Robert C. Martin", 2008)
    add_book("Fluent Python", "Luciano Ramalho", 2022)
    add_book("Atomic Habits", "James Clear", 2018)

    print("\nყველა წიგნი:")
    for b in get_all_books():
        print(" ", b)

    print("\nავტორით ძიება (George Orwell):")
    for b in find_books_by_author("George Orwell"):
        print(" ", b)

    print("\nწიგნის გაცემა (ID=1):")
    borrow_book(1)

    print("\nხელმისაწვდომი წიგნები:")
    for b in get_available_books():
        print(" ", b)

    print("\nწიგნის წაშლა (ID=5):")
    delete_book(5)