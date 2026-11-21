"""Compara DFS e BFS quanto ao numero de movimentos."""
from src.grafo import Grafo
from src.algoritmos.dfs import dfs, reconstruir_caminho
from src.algoritmos.bfs import bfs, reconstruir_caminho as reconstruir_caminho_bfs
from atividades.comum import mostrar_rota


def executar(grafo: Grafo, origem: str, destino: str) -> None:
    predecessores_dfs, _ = dfs(grafo, origem)
    rota_dfs = reconstruir_caminho(predecessores_dfs, origem, destino)

    predecessores_bfs, distancias = bfs(grafo, origem)
    rota_bfs = reconstruir_caminho_bfs(predecessores_bfs, origem, destino)

    print("--- DFS ---")
    mostrar_rota(grafo, rota_dfs)
    print("--- BFS ---")
    mostrar_rota(grafo, rota_bfs)

    if rota_dfs is not None and rota_bfs is not None:
        movimentos_dfs = len(rota_dfs) - 1
        movimentos_bfs = distancias[destino]
        print("\nComparacao:")
        print(f"DFS: {movimentos_dfs} movimento(s).")
        print(f"BFS: {movimentos_bfs} movimento(s).")
    else:
        print("\nSem rota para comparar.")

    if rota_dfs is not None and rota_bfs is not None:
        try:
            from src.visualizacao import desenhar_comparacao_caminhos
            desenhar_comparacao_caminhos(grafo, rota_dfs, rota_bfs)
        except ModuleNotFoundError as erro:
            if erro.name in {"networkx", "matplotlib"}:
                print("Para exibir os caminhos, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
            else:
                raise