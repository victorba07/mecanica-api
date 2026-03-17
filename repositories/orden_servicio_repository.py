import pymysql
from database import connect_to_database

def get_ordenes():
    connection = connect_to_database()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM orden_servicio")
            return cursor.fetchall()
    finally:
        connection.close()

def get_orden_by_id(idorden: int):
    connection = connect_to_database()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM orden_servicio WHERE id_orden = %s", (idorden,))
            return cursor.fetchone()
    finally:
        connection.close()

def create_orden(orden_data):
    connection = connect_to_database()
    try:
        with connection.cursor() as cursor:
            sql = """
                INSERT INTO orden_servicio (vehiculo_id, descripcion, costo)
                VALUES (%s, %s, %s)
            """
            cursor.execute(sql, (
                orden_data.vehiculo_id,
                orden_data.descripcion,
                orden_data.costo
            ))
            connection.commit()
            return cursor.lastrowid
    finally:
        connection.close()
