"""Simple drawing helper for the weighted directed grid map."""
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from src.grafo import Grafo


CORES_TERRENO = {
    "grama": "#9bcf91",
    "terra": "#e8c477",
    "pedra": "#b8c2cc",
}


def desenhar_grafo(grafo: Grafo, titulo: str = "Mapa direcionado") -> None:
    """Draw vertices, one-way arrows, movement costs, and empty grid cells."""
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
    cores = [CORES_TERRENO.get(grafo.vertices[v].get("terreno"), "#9bcf91") for v in rede.nodes]

    figura, eixo = plt.subplots(figsize=(10, 7))
    nx.draw_networkx_nodes(
        rede, posicoes, node_color=cores, node_size=950,
        edgecolors="#344054", linewidths=1.2, ax=eixo,
    )
    nx.draw_networkx_edges(
        rede, posicoes, edge_color="#667085", width=1.4,
        arrows=True, arrowstyle="-|>", arrowsize=15,
        connectionstyle="arc3,rad=0.16", min_source_margin=16,
        min_target_margin=18, ax=eixo,
    )
    nx.draw_networkx_labels(rede, posicoes, font_size=9, font_weight="bold", ax=eixo)
    nx.draw_networkx_edge_labels(
        rede, posicoes,
        edge_labels={(u, v): str(dados["weight"]) for u, v, dados in rede.edges(data=True)},
        font_size=8, font_color="#344054", rotate=False,
        connectionstyle="arc3,rad=0.16", ax=eixo,
    )

    linhas = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
    colunas = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
    ocupadas = {(a["linha"], a["coluna"]) for a in grafo.vertices.values()
                if "linha" in a and "coluna" in a}
    if linhas and colunas:
        for linha in range(min(linhas), max(linhas) + 1):
            for coluna in range(min(colunas), max(colunas) + 1):
                if (linha, coluna) not in ocupadas:
                    eixo.scatter(coluna, -linha, marker="s", s=850,
                                 color="#f2f4f7", edgecolor="#98a2b3", zorder=1)
                    eixo.text(coluna, -linha, "obstaculo", ha="center", va="center",
                              fontsize=7, color="#667085", zorder=2)

    terrenos = sorted({a.get("terreno") for a in grafo.vertices.values()} - {None})
    legenda = [Patch(facecolor=CORES_TERRENO.get(t, "#9bcf91"), label=t.title()) for t in terrenos]
    if linhas and colunas and len(ocupadas) < (max(linhas) - min(linhas) + 1) * (max(colunas) - min(colunas) + 1):
        legenda.append(Patch(facecolor="#f2f4f7", edgecolor="#98a2b3", label="Obstaculo"))
    legenda.append(Line2D([0], [0], color="#667085", marker=">", label="Passagem direcionada"))

    eixo.set_title(titulo)
    eixo.set_aspect("equal")
    eixo.legend(handles=legenda, loc="upper left", bbox_to_anchor=(1.01, 1))
    eixo.margins(0.18)
    figura.tight_layout()
    plt.show()
