from contextlib import closing
import os
from pathlib import Path

from dotenv import load_dotenv
from pymysql import connect
from pymysql.cursors import DictCursor

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def conectar():
    return connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "semillas_app"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=os.getenv("MYSQL_DATABASE", "registro_semillas"),
        charset="utf8mb4",
        cursorclass=DictCursor,
        connect_timeout=5,
    )


def listar():
    with closing(conectar()) as conexion, conexion.cursor() as cursor:
        cursor.execute("SELECT id, cultivo, area_m2, descripcion, cantidad_semillas FROM lotes ORDER BY id")
        return cursor.fetchall()


def registrar(lote):
    with closing(conectar()) as conexion, conexion.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO lotes (cultivo, area_m2, descripcion, cantidad_semillas)
            VALUES (%(cultivo)s, %(area_m2)s, %(descripcion)s, %(cantidad_semillas)s)
            """,
            lote,
        )
        lote_id = cursor.lastrowid
        conexion.commit()
        return {"id": lote_id, **lote}


def eliminar(lote_id):
    with closing(conectar()) as conexion, conexion.cursor() as cursor:
        filas = cursor.execute("DELETE FROM lotes WHERE id = %s", (lote_id,))
        conexion.commit()
        return filas == 1
