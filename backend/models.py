from sqlalchemy import Column, Integer, String
from database import Base, engine, get_db  # ou juste Base si tu veux


class Person(Base):
    __tablename__ = "persons"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    telephone = Column(String, unique=True, nullable=False)
