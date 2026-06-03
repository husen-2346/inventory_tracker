from sqlalchemy.orm import declarative_base
from sqlalchemy import Column , Integer , String , Float

Base = declarative_base()

class ProductDB(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    description = Column(String(500))
    price = Column(Float)
    quantity = Column(Integer)