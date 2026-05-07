from src.controllers.sessao_controller import SessaoController
from src.database import initialize_database
from src.repositories.cinema_repository import CinemaRepository
from src.repositories.sessao_repository import SessaoRepository
from src.services.sessao_service import SessaoService
from src.views.sessao_view import SessaoView


def build_app() -> SessaoView:
    sessao_repository = SessaoRepository()
    cinema_repository = CinemaRepository()
    sessao_service = SessaoService(sessao_repository, cinema_repository)
    sessao_controller = SessaoController(sessao_service)
    return SessaoView(sessao_controller)


def main() -> None:
    initialize_database()
    build_app().exibir_menu()


if __name__ == "__main__":
    main()
