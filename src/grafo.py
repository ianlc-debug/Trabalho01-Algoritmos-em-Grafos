"""Representacao de um digrafo ponderado por lista de adjacencia.

Cada arco e armazenado apenas no sentido permitido: u -> v. O custo fica
associado ao arco (movimento) e deve ser um numero positivo.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Hashable, Iterable

Vertice = Hashable


class Grafo:
    """Digrafo ponderado: vertices e lista de sucessores (destino, custo)."""

    def __init__(self) -> None:
        self.vertices: dict[Vertice, dict[str, Any]] = {}
        self.adjacencia: dict[Vertice, list[tuple[Vertice, float]]] = {}

    def adicionar_vertice(self, vertice: Vertice, **atributos: Any) -> None:
        if vertice in self.vertices:
            raise ValueError(f"Vertice ja cadastrado: {vertice!r}")
        self.vertices[vertice] = dict(atributos)
        self.adjacencia[vertice] = []

    def adicionar_arco(self, origem: Vertice, destino: Vertice, custo: float) -> None:
        """Adiciona somente origem -> destino; nao cria o arco de volta."""
        self._exigir_vertice(origem)
        self._exigir_vertice(destino)
        if isinstance(custo, bool) or not isinstance(custo, (int, float)) or custo <= 0:
            raise ValueError("O custo do arco deve ser um numero positivo")
        if any(v == destino for v, _ in self.adjacencia[origem]):
            raise ValueError(f"Arco duplicado: {origem!r} -> {destino!r}")
        self.adjacencia[origem].append((destino, custo))

    def remover_arco(self, origem: Vertice, destino: Vertice) -> bool:
        """Remove o arco orientado; retorna False se ele nao existia."""
        self._exigir_vertice(origem)
        self._exigir_vertice(destino)
        antes = len(self.adjacencia[origem])
        self.adjacencia[origem] = [(v, w) for v, w in self.adjacencia[origem] if v != destino]
        return len(self.adjacencia[origem]) != antes

    def sucessores(self, vertice: Vertice) -> list[tuple[Vertice, float]]:
        self._exigir_vertice(vertice)
        return list(self.adjacencia[vertice])

    def _exigir_vertice(self, vertice: Vertice) -> None:
        if vertice not in self.vertices:
            raise KeyError(f"Vertice nao encontrado: {vertice!r}")

    @property
    def ordem(self) -> int:
        return len(self.vertices)

    @property
    def tamanho(self) -> int:
        return sum(len(vizinhos) for vizinhos in self.adjacencia.values())

    @classmethod
    def de_dados(cls, dados: dict[str, Any]) -> "Grafo":
        grafo = cls()
        for registro in dados["vertices"]:
            registro = dict(registro)
            identificador = registro.pop("id")
            grafo.adicionar_vertice(identificador, **registro)
        for arco in dados["arcos"]:
            grafo.adicionar_arco(arco["origem"], arco["destino"], arco["custo"])
        return grafo

    @classmethod
    def de_json(cls, caminho: str | Path) -> "Grafo":
        with Path(caminho).open("r", encoding="utf-8") as arquivo:
            return cls.de_dados(json.load(arquivo))

    def para_dados(self) -> dict[str, Any]:
        return {
            "vertices": [{"id": v, **atributos} for v, atributos in self.vertices.items()],
            "arcos": [
                {"origem": u, "destino": v, "custo": custo}
                for u, vizinhos in self.adjacencia.items()
                for v, custo in vizinhos
            ],
        }
