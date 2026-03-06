from schemas.schemas import VehiculoCreate, VehiculoResponse
from repositories.vehiculo_repository import get_vehiculos, get_vehiculos_por_cliente, create_vehiculo


def list_vehiculos() -> list[dict]:
    return get_vehiculos()


def list_vehiculos_por_cliente(cliente_id: int) -> list[dict]:
    return get_vehiculos_por_cliente(cliente_id)


def add_vehiculo(vehiculo_data: VehiculoCreate) -> VehiculoResponse:
    new_id = create_vehiculo(vehiculo_data)
    return VehiculoResponse(idvehi=new_id, **vehiculo_data.dict())
