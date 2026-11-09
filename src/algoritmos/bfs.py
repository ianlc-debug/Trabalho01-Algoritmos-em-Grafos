"""Busca em largura (BFS): menor numero de arcos em digrafo nao ponderado."""
from collections import deque
from typing import Hashable
from src.grafo import Grafo

Vertice = Hashable


def bfs(grafo: Grafo, origem: Vertice) -> tuple[dict[Vertice, Vertice | None], dict[Vertice, int | float]]:
    """Retorna predecessor e numero minimo de arcos desde origem.

    Como no pseudocodigo dos slides, a fila explora por niveis e pai[v] e
    definido quando v e descoberto. A distancia infinita equivale a cor BRANCO;
    inserir na fila equivale a marcar CINZA. Cada arco conta como um movimento,
    sem considerar seu peso. Vertices inalcançaveis ficam a distancia infinita.
    Complexidade: O(|V| + |E|), usando lista de adjacencia.
    """
    if origem not in grafo.vertices:
        raise KeyError(f"Vertice nao encontrado: {origem!r}")
    predecessor = {v: None for v in grafo.vertices}
    distancia = {v: float("inf") for v in grafo.vertices}
    distancia[origem] = 0
    fila = deque([origem])

    while fila:
        u = fila.popleft()
        for v, _custo in grafo.adjacencia[u]:
            if distancia[v] == float("inf"):
                distancia[v] = distancia[u] + 1
                predecessor[v] = u
                fila.append(v)
    return predecessor, distancia


def reconstruir_caminho(predecessor: dict[Vertice, Vertice | None], origem: Vertice,
                        destino: Vertice) -> list[Vertice] | None:
    """Reconstrui caminho de origem ate destino; None se nao alcancavel."""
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


def caminho_bfs(grafo: Grafo, origem: Vertice, destino: Vertice) -> list[Vertice] | None:
    predecessor, _ = bfs(grafo, origem)
    return reconstruir_caminho(predecessor, origem, destino)
