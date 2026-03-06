from database import connect_to_database
from schemas.schemas import Clientecreate


def get_clientes():
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM cliente")
            return cursor.fetchall()
    finally:
        conn.close()


def create_cliente(cliente: Clientecreate) -> int:
    conn = connect_to_database()
    try:
        with conn.cursor() as cursor:
            sql = (
                "INSERT INTO cliente (nombre, telefono, email)"
                " VALUES (%s, %s, %s)"
            )
            cursor.execute(sql, (cliente.nombre, cliente.telefono, cliente.email))
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()
