from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "postgresql://fastapi_db_dnx4_user:TbGZnkqlzX6PnAJGPu6K7d4hCDEZCU1r@dpg-d61lv563jp1c739038s0-a.singapore-postgres.render.com/fastapi_db_dnx4"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
