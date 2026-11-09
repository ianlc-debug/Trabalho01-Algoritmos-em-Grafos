from pathlib import Path

from src.grafo import Grafo
from src.algoritmos.bfs import bfs, caminho_bfs
from src.algoritmos.dfs import dfs, caminho_dfs
from src.algoritmos.dijkstra import dijkstra, caminho_dijkstra


PASTA_PROJETO = Path(__file__).resolve().parent
MAPAS = {
    "1": ("Mapa padrão", PASTA_PROJETO / "data" / "mapa_padrao.json"),
    "2": ("Mapa com bloqueios", PASTA_PROJETO / "data" / "mapa_bloqueios.json"),
}


def escolher_opcao(pergunta: str, opcoes: dict[str, str]) -> str:
    while True:
        valor = input(pergunta).strip()
        if valor in opcoes:
            return valor
        print("Opção inválida. Escolha uma das opções exibidas.")


def custo_da_rota(grafo: Grafo, rota: list[str]) -> float:
    total = 0
    for origem, destino in zip(rota, rota[1:]):
        total += next(custo for vizinho, custo in grafo.adjacencia[origem] if vizinho == destino)
    return total


def mostrar_rota(grafo: Grafo, rota: list[str] | None) -> None:
    if rota is None:
        print("Não existe rota entre esses pontos seguindo o sentido das passagens.")
        return
    print("Rota:", " -> ".join(rota))
    print(f"Movimentos: {len(rota) - 1}")
    print(f"Custo da rota: {custo_da_rota(grafo, rota):g}")


def executar() -> None:
    print("\n=== Navegação no mapa ===")
    print("Escolha o mapa:")
    for chave, (nome, _caminho) in MAPAS.items():
        print(f"  {chave}. {nome}")
    mapa_escolhido = escolher_opcao("> ", {k: v[0] for k, v in MAPAS.items()})
    nome_mapa, caminho_mapa = MAPAS[mapa_escolhido]
    grafo = Grafo.de_json(caminho_mapa)

    ver_desenho = input("Desenhar o mapa agora? (s/N): ").strip().lower()
    if ver_desenho in {"s", "sim"}:
        try:
            from src.visualizacao import desenhar_grafo
            desenhar_grafo(grafo, titulo=nome_mapa)
        except ModuleNotFoundError as erro:
            if erro.name in {"networkx", "matplotlib"}:
                print("Para desenhar, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
            else:
                raise

    print(f"\n{nome_mapa}: {grafo.ordem} posições e {grafo.tamanho} passagens direcionadas.")
    print("Posições:", ", ".join(map(str, grafo.vertices)))
    origem = input("Origem [A1]: ").strip() or "A1"
    destino = input("Destino [E5]: ").strip() or "E5"
    if origem not in grafo.vertices or destino not in grafo.vertices:
        print("Origem ou destino inválido. Confira a lista de posições acima.")
        return

    print("\nEscolha o que deseja executar:")
    opcoes = {"1": "DFS", "2": "BFS", "3": "Dijkstra", "4": "Comparar os três"}
    for chave, nome in opcoes.items():
        print(f"  {chave}. {nome}")
    escolha = escolher_opcao("> ", opcoes)

    if escolha in ("1", "4"):
        print("\n--- DFS: alcançabilidade e rota encontrada ---")
        _predecessores, alcancaveis = dfs(grafo, origem)
        print("Alcançáveis:", ", ".join(sorted(alcancaveis)))
        mostrar_rota(grafo, caminho_dfs(grafo, origem, destino))

    if escolha in ("2", "4"):
        print("\n--- BFS: menor número de movimentos ---")
        _predecessores, distancias = bfs(grafo, origem)
        rota = caminho_bfs(grafo, origem, destino)
        mostrar_rota(grafo, rota)
        if rota is not None:
            print(f"Menor número de movimentos: {distancias[destino]:g}")

    if escolha in ("3", "4"):
        print("\n--- Dijkstra: menor custo total ---")
        _predecessores, distancias = dijkstra(grafo, origem)
        rota, custo = caminho_dijkstra(grafo, origem, destino)
        mostrar_rota(grafo, rota)
        if rota is not None:
            print(f"Custo mínimo: {custo:g}")
        inalcancaveis = [v for v, d in distancias.items() if d == float("inf")]
        if inalcancaveis:
            print("Inalcançáveis pela origem:", ", ".join(map(str, inalcancaveis)))


if __name__ == "__main__":
    try:
        executar()
    except (KeyboardInterrupt, EOFError):
        print("\nExecução encerrada.")
