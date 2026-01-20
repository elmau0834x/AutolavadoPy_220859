from fastapi import FastAPI
from uuid import UUID,uuid4
from typing import List, Optional
from model import Usuario
from model import Genero, Role, Usuario

app = FastAPI()

db: List[Usuario] = [
    Usuario(
        id=uuid4(),
        primerNombre="Juan",
        apellido="Pérez",
        genero=Genero.masculino,
        roles=[Role.user]
    ),
    Usuario(
        id=uuid4(),
        primerNombre="María",
        apellido="Gómez",
        genero=Genero.femenino,
        roles=[Role.admin, Role.user]
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Alex",
        apellido="Smith",
        genero=Genero.otro,
        roles=[Role.guest]
    )
]

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/api/v1/user")
async def get_user() -> List[Usuario]:
    return db

@app.delete("/api/v1/user/{user_id}")
async def delete_user(user_id: UUID) -> List[Usuario]:
    for user in db:
        if user.id == user_id:
            db.remove(user)
            return db
    return db
    
@app.put("/api/v1/user/{user_id}")
async def update_user(user_id: UUID, updated_user: Usuario) -> List[Usuario]:
    for index, user in enumerate(db):
        if user.id == user_id:
            db[index] = updated_user
            return db
    return db

@app.get("/api/v1/user/search/")
async def search_user(primerNombre: Optional[str] = None, apellido: Optional[str] = None) -> List[Usuario]:
    results = []
    for user in db:
        if primerNombre and user.primerNombre == primerNombre:
            results.append(user)
        elif apellido and user.apellido == apellido:
            results.append(user)
    return results