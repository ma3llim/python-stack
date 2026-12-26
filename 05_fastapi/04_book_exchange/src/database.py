from sqlmodel import SQLModel, create_engine, Session

# Create a SQLite database engine
DATABASE_URL = "sqlite:///books.db"

engine = create_engine(DATABASE_URL, echo=True)


def create_tables():
    """Create the database engine and initialize the database."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Dependency that provides a database session per request"""
    with Session(engine) as session:
        yield session
