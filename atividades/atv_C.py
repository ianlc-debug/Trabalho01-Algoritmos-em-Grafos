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
        return
    try:
        from src.visualizacao import desenhar_caminho
        desenhar_caminho(grafo, rota, "Dijkstra")
    except ModuleNotFoundError as erro:
        if erro.name in {"networkx", "matplotlib"}:
            print("Para desenhar a rota, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
        else:
            raise
