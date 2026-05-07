from src.database import get_connection, initialize_database


def seed_database() -> None:
    with get_connection() as connection:
        total = connection.execute("SELECT COUNT(*) FROM sessoes").fetchone()[0]
        if total > 0:
            print("Carga ignorada: ja existem sessoes cadastradas.")
            return

        cinema_cursor = connection.execute(
            """
            INSERT INTO cinemas (nome, capacidade, endereco, cidade, estado)
            VALUES (?, ?, ?, ?, ?)
            """,
            ("Cine Centro", 120, "Av. Principal, 100", "Curitiba", "PR"),
        )
        filme_cursor = connection.execute(
            """
            INSERT INTO filmes (titulo, duracao_minutos, genero, classificacao)
            VALUES (?, ?, ?, ?)
            """,
            ("Horizonte Final", 110, "Aventura", "12 anos"),
        )
        connection.execute(
            """
            INSERT INTO sessoes (cinema_id, filme_id, sala, data_hora, publico)
            VALUES (?, ?, ?, ?, ?)
            """,
            (cinema_cursor.lastrowid, filme_cursor.lastrowid, "Sala 1", "2026-05-08 19:30", 0),
        )
        print("Carga inicial criada com sucesso.")


def main() -> None:
    initialize_database()
    seed_database()


if __name__ == "__main__":
    main()
