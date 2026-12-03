from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from . import db
from .schemas import Lote, LoteEntrada

app = FastAPI(title="Registro de lotes de semillas")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Content-Type"],
)


@app.get("/lotes", response_model=list[Lote])
def listar_lotes():
    return db.listar()


@app.post("/lotes", response_model=Lote, status_code=status.HTTP_201_CREATED)
def registrar_lote(lote: LoteEntrada):
    return db.registrar(lote.model_dump())


@app.delete("/lotes/{lote_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_lote(lote_id: int):
    if not 1 <= lote_id <= 4_294_967_295 or not db.eliminar(lote_id):
        raise HTTPException(status_code=404, detail="El lote no existe")
