from src.database import get_connection
from src.models.entities import Sessao


class SessaoRepository:
    def buscar_por_id(self, sessao_id: int) -> Sessao | None:
        with get_connection() as connection:
            row = connection.execute(
                "SELECT * FROM sessoes WHERE id = ?",
                (sessao_id,),
            ).fetchone()

        if row is None:
            return None

        return self._to_entity(row)

    def listar(self) -> list[Sessao]:
        with get_connection() as connection:
            rows = connection.execute(
                "SELECT * FROM sessoes ORDER BY data_hora"
            ).fetchall()

        return [self._to_entity(row) for row in rows]

    def atualizar_publico(self, sessao_id: int, publico: int) -> Sessao:
        with get_connection() as connection:
            connection.execute(
                "UPDATE sessoes SET publico = ? WHERE id = ?",
                (publico, sessao_id),
            )

        sessao = self.buscar_por_id(sessao_id)
        if sessao is None:
            raise ValueError("Sessao nao encontrada.")
        return sessao

    def _to_entity(self, row) -> Sessao:
        return Sessao(
            id=row["id"],
            cinema_id=row["cinema_id"],
            filme_id=row["filme_id"],
            sala=row["sala"],
            data_hora=row["data_hora"],
            publico=row["publico"],
        )
