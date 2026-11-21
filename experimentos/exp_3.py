"""Demonstra bloqueio e liberacao de passagens com mapas completos."""
from src.grafo import Grafo
from src.algoritmos.bfs import caminho_bfs
from src.algoritmos.dijkstra import caminho_dijkstra
from atividades.comum import mostrar_rota


def _comparar(grafo: Grafo, origem: str, destino: str, rotulo: str) -> tuple[list[str] | None, list[str] | None]:
    print(rotulo)
    print("BFS:")
    rota_bfs = caminho_bfs(grafo, origem, destino)
    mostrar_rota(grafo, rota_bfs)
    rota_dijkstra, custo = caminho_dijkstra(grafo, origem, destino)
    print("Dijkstra:")
    mostrar_rota(grafo, rota_dijkstra)
    if rota_dijkstra is not None:
        print(f"Custo minimo: {custo:g}")
    return rota_bfs, rota_dijkstra


def _registrar_rotas(
    casos: list[tuple[str, Grafo, str, str, list[str] | None, list[str] | None, tuple[str, str], bool]],
    rotulo: str,
    grafo: Grafo,
    origem: str,
    destino: str,
    rotas: tuple[list[str] | None, list[str] | None],
    passagem: tuple[str, str],
    ativa: bool,
) -> None:
    rota_bfs, rota_dijkstra = rotas
    casos.append((rotulo, grafo, origem, destino, rota_bfs, rota_dijkstra, passagem, ativa))


def _mostrar_comparacao(
    casos: list[tuple[str, Grafo, str, str, list[str] | None, list[str] | None, tuple[str, str], bool]],
) -> None:
    if not casos:
        return
    try:
        from src.visualizacao import desenhar_comparacao_estados_rotas
        desenhar_comparacao_estados_rotas(casos)
    except ModuleNotFoundError as erro:
        if erro.name in {"networkx", "matplotlib"}:
            print("Para exibir os mapas, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
        else:
            raise


def executar(mapa_padrao: Grafo, mapa_bloqueado: Grafo) -> None:
    origem_bloqueio, destino_bloqueio = "A1", "B1"
    print("1) Bloquear A1 -> B1 no mapa padrao; rota comparada: A1 -> B1.")
    antes = Grafo.de_dados(mapa_padrao.para_dados())
    depois = Grafo.de_dados(mapa_padrao.para_dados())
    depois.remover_arco("A1", "B1")

    casos_bloqueio: list[tuple[str, Grafo, str, str, list[str] | None, list[str] | None, tuple[str, str], bool]] = []
    rotas = _comparar(antes, origem_bloqueio, destino_bloqueio, "Antes do bloqueio:")
    _registrar_rotas(casos_bloqueio, "Antes do bloqueio", antes, origem_bloqueio, destino_bloqueio, rotas, ("A1", "B1"), True)
    rotas = _comparar(depois, origem_bloqueio, destino_bloqueio, "Depois do bloqueio:")
    _registrar_rotas(casos_bloqueio, "Depois do bloqueio", depois, origem_bloqueio, destino_bloqueio, rotas, ("A1", "B1"), False)
    _mostrar_comparacao(casos_bloqueio)

    origem_liberacao, destino_liberacao = "A1", "B2"
    print("\n2) Liberar A1 -> B2 no mapa com bloqueios; rota comparada: A1 -> B2.")
    bloqueado = Grafo.de_dados(mapa_bloqueado.para_dados())
    liberado = Grafo.de_dados(mapa_bloqueado.para_dados())
    liberado.adicionar_arco("A1", "B2", 1)

    casos_liberacao: list[tuple[str, Grafo, str, str, list[str] | None, list[str] | None, tuple[str, str], bool]] = []
    rotas = _comparar(bloqueado, origem_liberacao, destino_liberacao, "Antes da liberacao:")
    _registrar_rotas(casos_liberacao, "Antes da liberacao", bloqueado, origem_liberacao, destino_liberacao, rotas, ("A1", "B2"), False)
    rotas = _comparar(liberado, origem_liberacao, destino_liberacao, "Depois da liberacao:")
    _registrar_rotas(casos_liberacao, "Depois da liberacao", liberado, origem_liberacao, destino_liberacao, rotas, ("A1", "B2"), True)
    _mostrar_comparacao(casos_liberacao)