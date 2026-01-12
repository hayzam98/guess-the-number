"""
Database configuration and models for Guess the Number game
"""
import os
from datetime import datetime
from dotenv import load_dotenv
from sqlalchemy import create_engine, String, DateTime, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

# Load environment variables from .env file
# This MUST be called before accessing os.getenv()
load_dotenv()

print(f"[DEBUG] Cargando .env desde database.py")
print(f"[DEBUG] DATABASE_URL encontrada: {os.getenv('DATABASE_URL') is not None}")

class Base(DeclarativeBase):
    """Base class for all database models"""
    pass


class GameRecord(Base):
    """Model to store game records"""
    __tablename__ = 'game_records'
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    game_id: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    min_range: Mapped[int] = mapped_column(nullable=False)
    max_range: Mapped[int] = mapped_column(nullable=False)
    attempts: Mapped[int] = mapped_column(nullable=False)
    won: Mapped[bool] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    def __repr__(self):
        return f"<GameRecord(game_id={self.game_id}, attempts={self.attempts}, won={self.won})>"


# Get DATABASE_URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    # If not found, try to load .env again (fallback)
    print("[WARNING] DATABASE_URL not found, trying to load .env again...")
    from pathlib import Path
    env_path = Path('.env')
    if env_path.exists():
        print(f"[INFO] .env file exists at: {env_path.absolute()}")
        load_dotenv(override=True)
        DATABASE_URL = os.getenv("DATABASE_URL")
        if DATABASE_URL:
            print("[SUCCESS] DATABASE_URL loaded after retry")
        else:
            print("[ERROR] DATABASE_URL still not found after retry")
    else:
        print(f"[ERROR] .env file not found at: {env_path.absolute()}")
    
    if not DATABASE_URL:
        raise ValueError(
            "\n❌ ERROR: DATABASE_URL not found in environment variables\n"
            "Make sure you have a .env file in the project root with:\n"
            "DATABASE_URL=mysql+pymysql://game_user:password123@localhost:3306/guess_game"
        )

# Create SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    echo=False,  # Set to True to see SQL queries
    pool_pre_ping=True  # Verify connection before using
)

# Create SessionLocal for database queries
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")


def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

