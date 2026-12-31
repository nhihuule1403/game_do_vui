"""MySQL connection for the quiz game (database GameDoVui).

Connection settings come from environment variables (password is asked for if unset):
    MYSQL_HOST (default localhost), MYSQL_PORT (3306), MYSQL_USER (root), MYSQL_PASSWORD
"""

import os
from getpass import getpass
from pathlib import Path

import mysql.connector
from mysql.connector import errorcode

DB_NAME = "GameDoVui"
SCHEMA_FILE = Path(__file__).with_name("schema.sql")


def connect():
    """Connect to MySQL; on the first run also create the database from schema.sql."""
    password = os.environ.get("MYSQL_PASSWORD")
    if password is None:
        password = getpass("Mật khẩu MySQL: ")

    conn = mysql.connector.connect(
        host=os.environ.get("MYSQL_HOST", "localhost"),
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=os.environ.get("MYSQL_USER", "root"),
        password=password,
        connection_timeout=5,
        autocommit=True,
    )
    try:
        conn.database = DB_NAME
    except mysql.connector.Error as err:
        if err.errno != errorcode.ER_BAD_DB_ERROR:
            raise
        print("Chạy lần đầu: đang tạo cơ sở dữ liệu...")
        run_schema(conn)
    return conn


def run_schema(conn):
    # Simple split: schema.sql has no ';' inside strings or comments
    with conn.cursor() as cursor:
        for statement in SCHEMA_FILE.read_text(encoding="utf-8").split(";"):
            if statement.strip():
                cursor.execute(statement)
