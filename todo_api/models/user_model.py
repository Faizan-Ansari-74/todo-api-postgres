from sqlalchemy import Column, Integer, String, Boolean,ForeignKey
from config.database import Base
# from sqlalchemy.ext.declarative import declarative_base

# Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    Created_at = Column(String, nullable=False)
