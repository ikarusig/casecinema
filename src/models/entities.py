from dataclasses import dataclass


@dataclass(frozen=True)
class Cinema:
    id: int
    nome: str
    capacidade: int
    endereco: str
    cidade: str
    estado: str


@dataclass(frozen=True)
class Filme:
    id: int
    titulo: str
    duracao_minutos: int
    genero: str
    classificacao: str


@dataclass(frozen=True)
class Sessao:
    id: int
    cinema_id: int
    filme_id: int
    sala: str
    data_hora: str
    publico: int
