from src.database import get_connection
from src.models.entities import Cinema


class CinemaRepository:
    def buscar_por_id(self, cinema_id: int) -> Cinema | None:
        with get_connection() as connection:
            row = connection.execute(
                "SELECT * FROM cinemas WHERE id = ?",
                (cinema_id,),
            ).fetchone()

        if row is None:
            return None

        return Cinema(
            id=row["id"],
            nome=row["nome"],
            capacidade=row["capacidade"],
            endereco=row["endereco"],
            cidade=row["cidade"],
            estado=row["estado"],
        )
