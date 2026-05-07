import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "cinema.db"


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database() -> None:
    with get_connection() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS cinemas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                capacidade INTEGER NOT NULL,
                endereco TEXT NOT NULL,
                cidade TEXT NOT NULL,
                estado TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS filmes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                duracao_minutos INTEGER NOT NULL,
                genero TEXT NOT NULL,
                classificacao TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS sessoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cinema_id INTEGER NOT NULL,
                filme_id INTEGER NOT NULL,
                sala TEXT NOT NULL,
                data_hora TEXT NOT NULL,
                publico INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY (cinema_id) REFERENCES cinemas(id),
                FOREIGN KEY (filme_id) REFERENCES filmes(id)
            );
            """
        )
