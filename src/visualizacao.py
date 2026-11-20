"""Desenha mapas direcionados com custos legiveis."""

import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from src.grafo import Grafo


CORES_TERRENO = {
    "grama": "#8fcf8a",
    "terra": "#edc66f",
    "pedra": "#c5d0dc",
}
COR_ARCO = "#58677d"
COR_MAO_UNICA = "#d05a36"


def desenhar_grafo(grafo: Grafo, titulo: str = "Mapa direcionado") -> None:
    """Desenha vertices, passagens direcionadas, custos e celulas vazias."""
    rede = nx.DiGraph()
    for vertice, atributos in grafo.vertices.items():
        rede.add_node(vertice, **atributos)
    for origem, vizinhos in grafo.adjacencia.items():
        for destino, custo in vizinhos:
            rede.add_edge(origem, destino, weight=custo)

    posicoes = {
        vertice: (atributos["coluna"], -atributos["linha"])
        for vertice, atributos in grafo.vertices.items()
    }
    cores_nos = [
        CORES_TERRENO.get(grafo.vertices[v].get("terreno"), "#8fcf8a")
        for v in rede.nodes
    ]

    pares = set(rede.edges)
    bidirecionais = [
        (u, v) for u, v in rede.edges if (v, u) in pares
    ]
    mao_unica = [
        (u, v) for u, v in rede.edges if (v, u) not in pares
    ]

    figura, eixo = plt.subplots(figsize=(11, 8), constrained_layout=True)
    nx.draw_networkx_nodes(
        rede, posicoes, node_color=cores_nos, node_size=1150,
        edgecolors="#344054", linewidths=1.5, ax=eixo,
    )
    nx.draw_networkx_labels(
        rede, posicoes, font_size=10, font_weight="bold", ax=eixo,
    )

    # Em arcos recíprocos, a mesma curvatura os coloca em lados opostos da linha.
    if bidirecionais:
        nx.draw_networkx_edges(
            rede, posicoes, edgelist=bidirecionais,
            edge_color=COR_ARCO, width=1.7, arrows=True,
            arrowstyle="-|>", arrowsize=17,
            connectionstyle="arc3,rad=0.24",
            min_source_margin=18, min_target_margin=20, ax=eixo,
        )
    if mao_unica:
        nx.draw_networkx_edges(
            rede, posicoes, edgelist=mao_unica,
            edge_color=COR_MAO_UNICA, width=2.6, style="dashed", arrows=True,
            arrowstyle="-|>", arrowsize=19,
            connectionstyle="arc3,rad=0.0",
            min_source_margin=18, min_target_margin=20, ax=eixo,
        )

    rotulos_pares = {
        (u, v): str(dados["weight"])
        for u, v, dados in rede.edges(data=True)
        if (v, u) in pares
    }
    rotulos_unicos = {
        (u, v): str(dados["weight"])
        for u, v, dados in rede.edges(data=True)
        if (v, u) not in pares
    }
    if rotulos_pares:
        nx.draw_networkx_edge_labels(
            rede, posicoes, edge_labels=rotulos_pares,
            font_size=9, font_color="#344054", rotate=False,
            label_pos=0.5,
            bbox={"facecolor": "white", "alpha": 0.88, "pad": 0.8, "edgecolor": "none"},
            connectionstyle="arc3,rad=0.24", ax=eixo,
        )
    if rotulos_unicos:
        nx.draw_networkx_edge_labels(
            rede, posicoes, edge_labels=rotulos_unicos,
            font_size=9, font_color=COR_MAO_UNICA, font_weight="bold",
            rotate=False, label_pos=0.52,
            bbox={"facecolor": "white", "alpha": 0.92, "pad": 1.0, "edgecolor": "none"},
            ax=eixo,
        )

    linhas = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
    colunas = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
    ocupadas = {
        (a["linha"], a["coluna"])
        for a in grafo.vertices.values()
        if "linha" in a and "coluna" in a
    }
    tem_obstaculo = False
    if linhas and colunas:
        for linha in range(min(linhas), max(linhas) + 1):
            for coluna in range(min(colunas), max(colunas) + 1):
                if (linha, coluna) not in ocupadas:
                    tem_obstaculo = True
                    eixo.scatter(
                        coluna, -linha, marker="s", s=1100,
                        facecolor="#f1f3f7", edgecolor="#7b8798",
                        linewidth=1.5, hatch="///", zorder=1,
                    )
                    eixo.text(
                        coluna, -linha, "OBSTACULO", ha="center", va="center",
                        fontsize=7.5, fontweight="bold", color="#58677d", zorder=2,
                    )

    terrenos = sorted({a.get("terreno") for a in grafo.vertices.values()} - {None})
    legenda = [
        Patch(facecolor=CORES_TERRENO.get(t, "#8fcf8a"), label=t.title())
        for t in terrenos
    ]
    if tem_obstaculo:
        legenda.append(Patch(
            facecolor="#f1f3f7", edgecolor="#7b8798", hatch="///", label="Obstaculo"
        ))
    if bidirecionais:
        legenda.append(Line2D(
            [0], [0], color=COR_ARCO, marker=">", linewidth=1.7,
            label="Passagem nos dois sentidos",
        ))
    if mao_unica:
        legenda.append(Line2D(
            [0], [0], color=COR_MAO_UNICA, marker=">", linestyle="--",
            linewidth=2.4, label="Passagem de mao unica",
        ))

    eixo.set_title(titulo, fontsize=16, fontweight="bold", pad=18)
    eixo.set_aspect("equal")
    eixo.set_xticks([])
    eixo.set_yticks([])
    eixo.margins(0.25)
    for lado in eixo.spines.values():
        lado.set_visible(False)
    eixo.legend(handles=legenda, loc="upper left", bbox_to_anchor=(1.02, 1),
                frameon=True, fontsize=10)

    plt.show()
    plt.close(figura)



def desenhar_caminho(
    grafo: Grafo,
    caminho: list[str],
    algoritmo: str,
) -> None:
    """Desenha somente os vertices e arcos da rota encontrada."""
    if not caminho:
        raise ValueError("O caminho precisa conter ao menos um vertice.")

    rede = nx.DiGraph()
    for vertice in caminho:
        rede.add_node(vertice, **grafo.vertices[vertice])
    for origem, destino in zip(caminho, caminho[1:]):
        custo = next(
            peso for vizinho, peso in grafo.adjacencia[origem]
            if vizinho == destino
        )
        rede.add_edge(origem, destino, weight=custo)

    posicoes = {
        vertice: (atributos["coluna"], -atributos["linha"])
        for vertice, atributos in rede.nodes(data=True)
    }
    cores = [
        CORES_TERRENO.get(rede.nodes[v].get("terreno"), "#8fcf8a")
        for v in rede.nodes
    ]

    figura, eixo = plt.subplots(figsize=(10, 7), constrained_layout=True)
    nx.draw_networkx_nodes(
        rede, posicoes, node_color=cores, node_size=1150,
        edgecolors="#344054", linewidths=1.5, ax=eixo,
    )
    nx.draw_networkx_labels(
        rede, posicoes, font_size=10, font_weight="bold", ax=eixo,
    )
    if rede.number_of_edges():
        nx.draw_networkx_edges(
            rede, posicoes, edge_color=COR_ARCO, width=2.4,
            arrows=True, arrowstyle="-|>", arrowsize=20,
            min_source_margin=18, min_target_margin=20, ax=eixo,
        )
        nx.draw_networkx_edge_labels(
            rede, posicoes,
            edge_labels={(u, v): str(dados["weight"])
                         for u, v, dados in rede.edges(data=True)},
            font_size=10, font_color="#344054", rotate=False,
            bbox={"facecolor": "white", "alpha": 0.9, "pad": 0.8, "edgecolor": "none"},
            ax=eixo,
        )

    terrenos = sorted({rede.nodes[v].get("terreno") for v in rede.nodes} - {None})
    legenda = [
        Patch(facecolor=CORES_TERRENO.get(t, "#8fcf8a"), label=t.title())
        for t in terrenos
    ]
    if rede.number_of_edges():
        legenda.append(Line2D(
            [0], [0], color=COR_ARCO, marker=">", linewidth=2.4,
            label="Movimento da rota",
        ))
    eixo.set_title(f"Caminho encontrado por {algoritmo}", fontsize=15, fontweight="bold")
    linhas_mapa = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
    colunas_mapa = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
    if linhas_mapa and colunas_mapa:
        eixo.set_xlim(min(colunas_mapa) - 0.5, max(colunas_mapa) + 0.5)
        eixo.set_ylim(-max(linhas_mapa) - 0.5, -min(linhas_mapa) + 0.5)

    eixo.set_aspect("equal")
    eixo.set_xticks([])
    eixo.set_yticks([])
    for lado in eixo.spines.values():
        lado.set_visible(False)
    if legenda:
        eixo.legend(handles=legenda, loc="upper left", bbox_to_anchor=(1.02, 1))

    plt.show()
    plt.close(figura)
