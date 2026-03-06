from fastapi import APIRouter
from schemas.schemas import (
    Clientecreate,
    VehiculoCreate,
    ClienteVehiculoCreate,
)
from repositories.cliente_repository import get_clientes, create_cliente
from repositories.vehiculo_repository import get_vehiculos, get_vehiculos_por_cliente, create_vehiculo

router = APIRouter()


@router.get("/clientes")
def ver_clientes():
    return get_clientes()


@router.post("/clientes")
def crear_cliente_vehiculo(payload: ClienteVehiculoCreate):
    cliente_id = create_cliente(payload.cliente)
    
    vehiculo_data = VehiculoCreate(
        cliente_id=cliente_id,
        marca=payload.vehiculo.marca,
        modelo=payload.vehiculo.modelo,
    )
    vehiculo_id = create_vehiculo(vehiculo_data)

    return {
        "idcliente": cliente_id,
        "idvehi": vehiculo_id,
    }