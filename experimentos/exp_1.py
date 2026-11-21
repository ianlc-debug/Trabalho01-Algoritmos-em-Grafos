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

    rota_dfs = caminho_dfs(mapa_padrao, origem, destino)
    print("DFS:")
    mostrar_rota(mapa_padrao, rota_dfs)

    rota_bfs = caminho_bfs(mapa_padrao, origem, destino)
    print("BFS:")
    mostrar_rota(mapa_padrao, rota_bfs)

    rota_dijkstra, custo_dijkstra = caminho_dijkstra(mapa_padrao, origem, destino)
    print("Dijkstra:")
    mostrar_rota(mapa_padrao, rota_dijkstra)
    if custo_dijkstra != inf:
        print(f"Custo minimo: {custo_dijkstra:g}")

    if rota_dfs is not None and rota_bfs is not None and rota_dijkstra is not None:
        try:
            from src.visualizacao import desenhar_comparacao_rotas
            desenhar_comparacao_rotas(
                mapa_padrao,
                [("DFS", rota_dfs), ("BFS", rota_bfs), ("Dijkstra", rota_dijkstra)],
            )
        except ModuleNotFoundError as erro:
            if erro.name in {"networkx", "matplotlib"}:
                print("Para exibir as rotas, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
            else:
                raise

    print("\nMapa com bloqueios, de A1 ate E5:")
    print("DFS:")
    mostrar_rota(mapa_bloqueado, caminho_dfs(mapa_bloqueado, origem, destino))
    print("BFS:")
    mostrar_rota(mapa_bloqueado, caminho_bfs(mapa_bloqueado, origem, destino))
    rota, custo = caminho_dijkstra(mapa_bloqueado, origem, destino)
    print("Dijkstra:")
    mostrar_rota(mapa_bloqueado, rota)
    print(f"Custo minimo: {'infinito' if custo == inf else f'{custo:g}'}")