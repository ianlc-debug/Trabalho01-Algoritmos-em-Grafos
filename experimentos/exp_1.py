"""Compara DFS, BFS e Dijkstra e demonstra destino inalcançavel."""
from math import inf
from src.grafo import Grafo
from src.algoritmos.dfs import caminho_dfs
from src.algoritmos.bfs import caminho_bfs
from src.algoritmos.dijkstra import caminho_dijkstra
from atividades.comum import mostrar_rota


def executar(mapa_padrao: Grafo, mapa_bloqueado: Grafo) -> None:
    origem, destino = "A1", "E5"
    print("Mapa padrao, de A1 ate E5:")
    print("DFS (rota encontrada; pode nao ser minima):")
    mostrar_rota(mapa_padrao, caminho_dfs(mapa_padrao, origem, destino))
    print("BFS (menor numero de movimentos):")
    mostrar_rota(mapa_padrao, caminho_bfs(mapa_padrao, origem, destino))
    rota, custo = caminho_dijkstra(mapa_padrao, origem, destino)
    print("Dijkstra (menor custo total):")
    mostrar_rota(mapa_padrao, rota)
    if custo != inf:
        print(f"Custo minimo: {custo:g}")
    print("\nMapa com bloqueios, de A1 ate E5:")
    print("E5 deve estar inalcançavel devido ao isolamento no mapa alterado.")
    print("DFS:")
    mostrar_rota(mapa_bloqueado, caminho_dfs(mapa_bloqueado, origem, destino))
    print("BFS:")
    mostrar_rota(mapa_bloqueado, caminho_bfs(mapa_bloqueado, origem, destino))
    rota, custo = caminho_dijkstra(mapa_bloqueado, origem, destino)
    print("Dijkstra:")
    mostrar_rota(mapa_bloqueado, rota)
    print(f"Custo minimo: {'infinito' if custo == inf else f'{custo:g}'}")
