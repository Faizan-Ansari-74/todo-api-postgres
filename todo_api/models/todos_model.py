from sqlalchemy import Column, Integer, String, Boolean,ForeignKey
# from sqlalchemy.ext.declarative import declarative_base
from config.database import Base
from models.user_model import User
from sqlalchemy.orm import relationship
# Base = declarative_base()

class Todos(Base):
    __tablename__ = "todos"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    # address = relationship("address", back_populates="todos")

# class address(Base):
#     __tablename__ = "address"
    
#     id = Column(Integer, primary_key=True, index=True)
#     street = Column(String, index=True, nullable=False)
#     city = Column(String, nullable=False)
#     state = Column(String, nullable=False)
#     zip_code = Column(String, nullable=False)
#     User_Id = Column(Integer, ForeignKey("user.id"), nullable=False)
#     # user = relationship("User", back_populates="addresses")
      