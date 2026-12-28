from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

# 加载 backend/.env 文件（与 backup_service.py、main.py 保持一致）
# .env 文件路径相对于 database.py 所在目录，即 backend/.env
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL environment variable is not set.\n"
        "Please configure it in backend/.env:\n"
        "  DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/it_assets\n"
        "\n"
        "This project requires psycopg v3 (psycopg>=3.3.4) as the database driver.\n"
        "Make sure the driver is installed: pip install psycopg>=3.3.4"
    )

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
