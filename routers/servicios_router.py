from fastapi import APIRouter
from schemas.schemas import ServicioCreate, ServicioResponse
from services.servicios_service import (
    list_servicios,
    get_servicio,
    add_servicio,
    modify_servicio,
    remove_servicio,
)

router = APIRouter()


@router.get("/servicios")
def ver_servicios():
    return list_servicios()


@router.get("/servicios/{idservicio}")
def ver_servicio(idservicio: int):
    return get_servicio(idservicio)


@router.post("/servicios")
def crear_servicio(servicio: ServicioCreate):
    return add_servicio(servicio)


@router.put("/servicios/{idservicio}")
def actualizar_servicio(idservicio: int, servicio: ServicioCreate):
    return modify_servicio(idservicio, servicio)


@router.delete("/servicios/{idservicio}")
def eliminar_servicio(idservicio: int):
    remove_servicio(idservicio)
    return {"message": f"Servicio {idservicio} eliminado"}
