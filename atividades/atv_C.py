"""Menor custo total com Dijkstra."""
from math import inf
from src.grafo import Grafo
from src.algoritmos.dijkstra import dijkstra, caminho_dijkstra
from atividades.comum import mostrar_rota


def executar(grafo: Grafo, origem: str, destino: str) -> None:
    _, distancias = dijkstra(grafo, origem)
    rota, custo = caminho_dijkstra(grafo, origem, destino)
    mostrar_rota(grafo, rota)
    if rota is not None:
        print(f"Custo minimo (Dijkstra): {custo:g}")
    else:
        print(f"Custo minimo: {'infinito' if distancias[destino] == inf else distancias[destino]}")
