from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from database import Base, engine, get_db
from models import Person

from pydantic import BaseModel, constr

# Créer la base si elle n'existe pas
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Contact Manager API")

# Pydantic schema pour les requêtes et réponses
class PersonCreate(BaseModel):
    nom: constr(min_length=1)
    prenom: constr(min_length=1)
    telephone: constr(min_length=1)

class PersonResponse(PersonCreate):
    id: int

    class Config:
        orm_mode = True

# POST /personnes
@app.post("/personnes", response_model=PersonResponse)
def create_person(person: PersonCreate, db: Session = Depends(get_db)):
    existing = db.query(Person).filter(Person.telephone == person.telephone).first()
    if existing:
        raise HTTPException(status_code=400, detail="Numéro de téléphone déjà utilisé")
    db_person = Person(nom=person.nom, prenom=person.prenom, telephone=person.telephone)
    db.add(db_person)
    db.commit()
    db.refresh(db_person)
    return db_person

# GET /personnes
@app.get("/personnes", response_model=List[PersonResponse])
def get_persons(db: Session = Depends(get_db)):
    return db.query(Person).all()

# GET /personnes/{id}
@app.get("/personnes/{id}", response_model=PersonResponse)
def get_person(id: int, db: Session = Depends(get_db)):
    person = db.query(Person).filter(Person.id == id).first()
    if not person:
        raise HTTPException(status_code=404, detail="Contact non trouvé")
    return person

# DELETE /personnes/{id}
@app.delete("/personnes/{id}")
def delete_person(id: int, db: Session = Depends(get_db)):
    person = db.query(Person).filter(Person.id == id).first()
    if not person:
        raise HTTPException(status_code=404, detail="Contact non trouvé")
    db.delete(person)
    db.commit()
    return {"detail": "Contact supprimé avec succès"}
