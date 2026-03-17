from schemas.schemas import OrdenServicioCreate, OrdenServicioResponse
from repositories.orden_servicio_repository import (
    get_ordenes,
    get_orden_by_id,
    create_orden,
)

def list_ordenes() -> list[dict]:
    return get_ordenes()

def get_orden(idorden: int) -> dict:
    return get_orden_by_id(idorden)

def add_orden(orden_data: OrdenServicioCreate) -> dict:
    new_id = create_orden(orden_data)
    return {"id_orden": new_id, **orden_data.dict()}
