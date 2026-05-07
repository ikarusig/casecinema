from src.models.entities import Sessao
from src.services.sessao_service import SessaoService


class SessaoController:
    def __init__(self, sessao_service: SessaoService) -> None:
        self.sessao_service = sessao_service

    def listar_sessoes(self) -> list[Sessao]:
        return self.sessao_service.listar_sessoes()

    def registrar_publico(self, sessao_id: int, publico: int) -> Sessao:
        return self.sessao_service.registrar_publico(sessao_id, publico)
