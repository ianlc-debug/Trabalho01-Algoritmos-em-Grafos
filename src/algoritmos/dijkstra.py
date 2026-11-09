"""Dijkstra por relaxamento e fila de prioridade minima."""
from heapq import heappop, heappush
from itertools import count
from math import inf
from typing import Hashable
from src.grafo import Grafo

Vertice = Hashable


def dijkstra(grafo: Grafo, origem: Vertice) -> tuple[dict[Vertice, Vertice | None], dict[Vertice, float]]:
    """Calcula distancias minimas e predecessores a partir de origem.

    Todos os custos precisam ser positivos, como exige o enunciado (os slides
    demonstram a garantia para pesos nao negativos). Cada melhora relaxa um arco.
    A heap guarda os vertices alcancados; uma nova entrada para v implementa
    diminuaChave(Q, v, dist[v]) dos slides. Entradas antigas sao ignoradas ao
    extrair o minimo. Vertices inalcançaveis permanecem com distancia infinita.
    Complexidade com heap e lista de adjacencia: O((|V| + |E|) log |V|).
    """
    if origem not in grafo.vertices:
        raise KeyError(f"Vertice nao encontrado: {origem!r}")
    predecessor: dict[Vertice, Vertice | None] = {v: None for v in grafo.vertices}
    distancia = {v: inf for v in grafo.vertices}
    distancia[origem] = 0
    ordem = count()
    fila: list[tuple[float, int, Vertice]] = [(0, next(ordem), origem)]

    while fila:
        distancia_u, _ordem, u = heappop(fila)
        if distancia_u != distancia[u]:
            continue  # entrada antiga deixada na heap apos uma melhora
        for v, custo in grafo.adjacencia[u]:
            nova_distancia = distancia[u] + custo  # relaxamento do arco u -> v
            if nova_distancia < distancia[v]:
                distancia[v] = nova_distancia
                predecessor[v] = u
                heappush(fila, (nova_distancia, next(ordem), v))
    return predecessor, distancia


def reconstruir_caminho(predecessor: dict[Vertice, Vertice | None], origem: Vertice,
                        destino: Vertice) -> list[Vertice] | None:
    """Reconstrui caminho minimo; None se destino nao e alcancavel."""
    if origem not in predecessor or destino not in predecessor:
        raise KeyError("Origem ou destino nao consta no vetor de predecessores")
    caminho = []
    atual: Vertice | None = destino
    while atual is not None:
        caminho.append(atual)
        if atual == origem:
            caminho.reverse()
            return caminho
        atual = predecessor[atual]
    return None


def caminho_dijkstra(grafo: Grafo, origem: Vertice, destino: Vertice) -> tuple[list[Vertice] | None, float]:
    """Retorna (caminho de custo minimo, custo); sem rota retorna (None, inf)."""
    predecessor, distancia = dijkstra(grafo, origem)
    return reconstruir_caminho(predecessor, origem, destino), distancia[destino]
