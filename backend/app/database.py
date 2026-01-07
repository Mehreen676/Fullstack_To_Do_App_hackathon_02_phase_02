"""
Database connection and session management.
Provides SQLModel engine and session dependencies.
"""
from sqlmodel import Session, create_engine
from typing import Generator
from .config import settings


# Create SQLModel engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,  # Log SQL queries in debug mode
    pool_pre_ping=True,  # Verify connections before using
    pool_size=5,  # Connection pool size
    max_overflow=10,  # Max overflow connections
)


def get_db() -> Generator[Session, None, None]:
    """
    Database session dependency.

    Provides a database session for the duration of a request.
    Automatically commits on success or rolls back on error.

    Usage:
        @app.get("/endpoint")
        def endpoint(db: Session = Depends(get_db)):
            # Use db session here
            pass
    """
    with Session(engine) as session:
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


def init_db():
    """
    Initialize database tables.

    Creates all tables defined in SQLModel models.
    Called on application startup.
    """
    from sqlmodel import SQLModel
    # Import all models here to ensure they're registered
    from .models import task, user  # noqa: F401

    SQLModel.metadata.create_all(engine)
