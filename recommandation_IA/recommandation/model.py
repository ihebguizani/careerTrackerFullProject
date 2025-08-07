from sqlalchemy import Column, Integer, String, Boolean
from recommandation.database import Base

class User(Base):
    __tablename__ = "user"

    userId = Column(Integer, primary_key=True)
    username = Column(String(100), unique=True)
    email = Column(String(255))
    firstname = Column(String(100))
    lastname = Column(String(100))
    profileImage = Column(String(255))
    enabled = Column(Boolean)
    skills = Column(String(1000))  # Ex: "python,angular,machine learning"
