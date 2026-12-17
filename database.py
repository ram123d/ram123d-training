from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# MySQL Database Connection URL
DATABASE_URL = "mysql+pymysql://root:rama@localhost:3306/studentdb"

# Create Database Engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Create Database Session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Create Base Class for Models
Base = declarative_base()

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()