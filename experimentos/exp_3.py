"""Demonstra bloqueio e liberacao de passagens."""
from src.grafo import Grafo
from src.algoritmos.bfs import caminho_bfs
from src.algoritmos.dijkstra import caminho_dijkstra
from atividades.comum import mostrar_rota


def _comparar(grafo: Grafo, origem: str, destino: str, rotulo: str) -> None:
    print(rotulo)
    print("BFS:")
    mostrar_rota(grafo, caminho_bfs(grafo, origem, destino))
    rota, custo = caminho_dijkstra(grafo, origem, destino)
    print("Dijkstra:")
    mostrar_rota(grafo, rota)
    if rota is not None:
        print(f"Custo minimo: {custo:g}")


def executar(mapa_padrao: Grafo, mapa_bloqueado: Grafo) -> None:
    print("1) Bloquear A1 -> B1 no mapa padrao, comparando a rota A1 -> B1.")
    antes = Grafo.de_dados(mapa_padrao.para_dados())
    depois = Grafo.de_dados(mapa_padrao.para_dados())
    depois.remover_arco("A1", "B1")
    _comparar(antes, "A1", "B1", "Antes do bloqueio:")
    _comparar(depois, "A1", "B1", "Depois do bloqueio:")

    print("\n2) Liberar A1 -> B2 no mapa com bloqueios, comparando A1 -> B2.")
    bloqueado = Grafo.de_dados(mapa_bloqueado.para_dados())
    liberado = Grafo.de_dados(mapa_bloqueado.para_dados())
    liberado.adicionar_arco("A1", "B2", 1)
    _comparar(bloqueado, "A1", "B2", "Antes da liberacao:")
    _comparar(liberado, "A1", "B2", "Depois da liberacao:")
    print("\nA liberacao altera a rota ate B2; E5 continua isolada no mapa com bloqueios.")
