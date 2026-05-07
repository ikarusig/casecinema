from src.models.entities import Sessao
from src.repositories.cinema_repository import CinemaRepository
from src.repositories.sessao_repository import SessaoRepository


class SessaoService:
    def __init__(
        self,
        sessao_repository: SessaoRepository,
        cinema_repository: CinemaRepository,
    ) -> None:
        self.sessao_repository = sessao_repository
        self.cinema_repository = cinema_repository

    def registrar_publico(self, sessao_id: int, publico: int) -> Sessao:
        sessao = self.sessao_repository.buscar_por_id(sessao_id)
        if sessao is None:
            raise ValueError("Sessao nao encontrada.")

        cinema = self.cinema_repository.buscar_por_id(sessao.cinema_id)
        if cinema is None:
            raise ValueError("Cinema da sessao nao encontrado.")

        if publico < 0:
            raise ValueError("O publico nao pode ser negativo.")

        if publico > cinema.capacidade:
            raise ValueError("O publico nao pode ultrapassar a capacidade do cinema.")

        return self.sessao_repository.atualizar_publico(sessao_id, publico)

    def listar_sessoes(self) -> list[Sessao]:
        return self.sessao_repository.listar()
