from schemas.schemas import ServicioCreate, ServicioResponse
from repositories.servicios_repository import (
    get_servicios,
    get_servicio_by_id,
    create_servicio,
    update_servicio,
    delete_servicio,
)


def list_servicios() -> list[dict]:
    return get_servicios()


def get_servicio(idservicio: int) -> dict:
    return get_servicio_by_id(idservicio)


def add_servicio(servicio_data: ServicioCreate) -> ServicioResponse:
    new_id = create_servicio(servicio_data)
    return ServicioResponse(idservicio=new_id, **servicio_data.dict())


def modify_servicio(idservicio: int, servicio_data: ServicioCreate) -> ServicioResponse:
    update_servicio(idservicio, servicio_data)
    return ServicioResponse(idservicio=idservicio, **servicio_data.dict())


def remove_servicio(idservicio: int) -> bool:
    return delete_servicio(idservicio)
