"""Menor numero de movimentos com BFS."""
from src.grafo import Grafo
from src.algoritmos.bfs import bfs, caminho_bfs
from atividades.comum import mostrar_rota


def executar(grafo: Grafo, origem: str, destino: str) -> None:
    _, distancias = bfs(grafo, origem)
    rota = caminho_bfs(grafo, origem, destino)
    mostrar_rota(grafo, rota)
    if rota is not None:
        print(f"Menor numero de movimentos (BFS): {distancias[destino]:g}")
