# Requisitos e Regras de Negócio

## Escopo do projeto

Sistema simples para uma rede de cinemas controlar filmes em cartaz, sessões e
público registrado em cada sessão.

## Requisitos funcionais principais

- RF01: Cadastrar e consultar cinemas.
- RF02: Cadastrar e consultar filmes, incluindo gênero, direção e elenco.
- RF03: Criar sessões para filmes em um cinema.
- RF04: Registrar o público presente em uma sessão.
- RF05: Consultar totais de público por sessão, filme e cinema.
- RF06: Permitir que espectadores consultem filmes e sessões disponíveis.

## Regras de negócio essenciais

- RN01: Toda sessão pertence a um cinema e a um filme.
- RN02: O público registrado não pode ser negativo.
- RN03: O público registrado não pode ultrapassar a capacidade do cinema.
- RN04: Uma sessão deve ter sala, data e horário definidos.
- RN05: Um cinema pode ter várias sessões no mesmo dia.
- RN06: Um filme pode estar em exibição em vários cinemas.
- RN07: A duração do filme deve ser considerada ao criar uma sessão.
- RN08: Deve haver intervalo mínimo de 15 minutos entre sessões da mesma sala.
- RN09: O total de público por filme ou cinema é a soma do público das sessões.

## Caso de uso implementado

O projeto implementa completamente o caso de uso **registrar público da sessão**,
usando arquitetura MVC + Service + Repository e persistência em SQLite.
