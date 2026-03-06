from database import connect_to_database
from schemas.schemas import VehiculoCreate


def get_vehiculos():
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM vehiculo")
            return cursor.fetchall()
    finally:
        conn.close()


def get_vehiculos_por_cliente(cliente_id: int):
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM vehiculo WHERE cliente_id = %s", (cliente_id,))
            return cursor.fetchall()
    finally:
        conn.close()


def create_vehiculo(vehiculo: VehiculoCreate) -> int:
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            sql = (
                "INSERT INTO vehiculo (cliente_id, marca, modelo)"
                " VALUES (%s, %s, %s)"
            )
            cursor.execute(sql, (vehiculo.cliente_id, vehiculo.marca, vehiculo.modelo))
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()
