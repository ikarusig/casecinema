from src.controllers.sessao_controller import SessaoController


class SessaoView:
    def __init__(self, controller: SessaoController) -> None:
        self.controller = controller

    def exibir_menu(self) -> None:
        while True:
            print("\nSistema Rede de Cinemas")
            print("1 - Listar sessoes")
            print("2 - Registrar publico da sessao")
            print("0 - Sair")

            opcao = input("Escolha: ").strip()

            if opcao == "1":
                self._listar_sessoes()
            elif opcao == "2":
                self._registrar_publico()
            elif opcao == "0":
                print("Encerrando.")
                return
            else:
                print("Opcao invalida.")

    def _listar_sessoes(self) -> None:
        sessoes = self.controller.listar_sessoes()
        if not sessoes:
            print("Nenhuma sessao cadastrada.")
            return

        for sessao in sessoes:
            print(
                f"#{sessao.id} | cinema {sessao.cinema_id} | filme {sessao.filme_id} | "
                f"{sessao.sala} | {sessao.data_hora} | publico: {sessao.publico}"
            )

    def _registrar_publico(self) -> None:
        try:
            sessao_id = int(input("ID da sessao: "))
            publico = int(input("Publico presente: "))
            sessao = self.controller.registrar_publico(sessao_id, publico)
        except ValueError as error:
            print(f"Erro: {error}")
            return

        print(f"Publico registrado com sucesso. Total da sessão: {sessao.publico}")
