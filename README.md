# Case Cinema

Projeto produzido para a aula 07-05-2026 para Estrutura de Dados.

Aluno: Enzo Daniel Abreu (ADS) - 26001513

## Caso de uso implementado

O caso de uso completo implementado é **"registrar público da sessão"**.

Camadas usadas:

- View: `src/views/sessao_view.py`
- Controller: `src/controllers/sessao_controller.py`
- Service: `src/services/sessao_service.py`
- Repository: `src/repositories/sessao_repository.py` e `src/repositories/cinema_repository.py`
- Persistência: SQLite via `sqlite3`, com banco gerado em `cinema.db`

## Como executar

1. **Iniciar aplicação** (cria banco de dados automaticamente):
   ```bash
   python -m src.app
   ```

2. **Carregar dados de exemplo** (opcional, em outro terminal):
   ```bash
   python -m src.seed
   ```

3. Use o menu interativo para registrar público em sessões.

## Documentos

- Requisitos e regras: `docs/requisitos.md`
- Diagramas UML: `docs/uml/*.puml`
