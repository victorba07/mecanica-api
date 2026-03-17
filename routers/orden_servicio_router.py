from fastapi import APIRouter
from schemas.schemas import OrdenServicioCreate, OrdenServicioResponse
from services.orden_servicio_service import (
    list_ordenes,
    get_orden,
    add_orden,
)

router = APIRouter()

@router.get("/ordenes")
def ver_ordenes():
    return list_ordenes()

@router.get("/ordenes/{idorden}")
def ver_orden(idorden: int):
    return get_orden(idorden)

@router.post("/ordenes")
def crear_orden(orden: OrdenServicioCreate):
    return add_orden(orden)
