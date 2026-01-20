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