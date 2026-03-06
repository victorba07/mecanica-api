from database import connect_to_database
from schemas.schemas import ServicioCreate


def get_servicios():
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM servicios")
            return cursor.fetchall()
    finally:
        conn.close()


def get_servicio_by_id(idservicio: int):
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM servicios WHERE idservicio = %s", (idservicio,))
            return cursor.fetchone()
    finally:
        conn.close()


def create_servicio(servicio: ServicioCreate) -> int:
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            sql = (
                "INSERT INTO servicios (nombre, descripcion, precio)"
                " VALUES (%s, %s, %s)"
            )
            cursor.execute(sql, (servicio.nombre, servicio.descripcion, servicio.precio))
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()


def update_servicio(idservicio: int, servicio: ServicioCreate) -> bool:
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            sql = (
                "UPDATE servicios SET nombre = %s, descripcion = %s, precio = %s"
                " WHERE idservicio = %s"
            )
            cursor.execute(sql, (servicio.nombre, servicio.descripcion, servicio.precio, idservicio))
            conn.commit()
            return cursor.rowcount > 0
    finally:
        conn.close()


def delete_servicio(idservicio: int) -> bool:
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM servicios WHERE idservicio = %s", (idservicio,))
            conn.commit()
            return cursor.rowcount > 0
    finally:
        conn.close()
