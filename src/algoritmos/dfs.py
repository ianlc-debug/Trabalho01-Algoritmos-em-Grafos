"""Busca em profundidade (DFS) recursiva para digrafos."""
from typing import Hashable
from src.grafo import Grafo

Vertice = Hashable


def dfs(grafo: Grafo, origem: Vertice) -> tuple[dict[Vertice, Vertice | None], set[Vertice]]:
    """Visita tudo que e alcancavel e retorna predecessor e conjunto visitado.

    Esta versao inicia pela origem e visita sua componente alcancavel; nos
    slides, GRAPHdfs percorre todos os componentes. O conjunto visitado equivale
    a pre[v] != -1 e predecessor[v] equivale a pa[v]. A ordem segue a lista. A rota
    recuperada e uma rota encontrada pela DFS, nao necessariamente minima.
    Complexidade: O(|V| + |E|); a recursao usa ate O(|V|) pilha.
    """
    if origem not in grafo.vertices:
        raise KeyError(f"Vertice nao encontrado: {origem!r}")
    predecessor: dict[Vertice, Vertice | None] = {v: None for v in grafo.vertices}
    visitado: set[Vertice] = set()

    def visitar(u: Vertice) -> None:
        visitado.add(u)
        for v, _custo in grafo.adjacencia[u]:
            if v not in visitado:
                predecessor[v] = u
                visitar(v)

    visitar(origem)
    return predecessor, visitado


def reconstruir_caminho(predecessor: dict[Vertice, Vertice | None], origem: Vertice,
                        destino: Vertice) -> list[Vertice] | None:
    """Reconstrui o caminho DFS; None se destino nao foi descoberto."""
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


def caminho_dfs(grafo: Grafo, origem: Vertice, destino: Vertice) -> list[Vertice] | None:
    predecessor, _ = dfs(grafo, origem)
    return reconstruir_caminho(predecessor, origem, destino)
