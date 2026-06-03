from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_URL = "mysql+pymysql://root:6363913220@localhost/fastapi_db"

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(autoflush=False , autocommit = False , bind=engine)

