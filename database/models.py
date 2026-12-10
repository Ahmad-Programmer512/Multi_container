from sqlalchemy import Column, Integer, String, Boolean
from database.database import Base

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, primary_key=True, nullable=False)
    description = Column(String, primary_key=True, nullable=False)
    completed = Column(Boolean, nullable=False)