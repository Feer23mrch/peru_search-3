"""
A* (A-Star)
f(n) = g(n) + h(n)
  g(n) = costo acumulado real
  h(n) = distancia Haversine directa al destino
Garantiza la ruta óptima si la heurística es admisible (no sobreestima).
"""

import time
import heapq
from data.grafo import heuristica


def astar(grafo, origen, destino):
    """
    Busca la ruta óptima usando A*.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms
    """
    inicio = time.perf_counter()

    g_origen = 0.0
    h_origen = heuristica(origen, destino)
    f_origen = g_origen + h_origen

    # Cola: (f, g, nodo, camino)
    cola = [(f_origen, g_origen, origen, [origen])]
    visitados = {}  # nodo: mejor_g conocido
    nodos_explorados = 0

    while cola:
        f, g, nodo_actual, camino = heapq.heappop(cola)

        if nodo_actual in visitados and visitados[nodo_actual] <= g:
            continue
        visitados[nodo_actual] = g
        nodos_explorados += 1

        if nodo_actual == destino:
            tiempo_ms = (time.perf_counter() - inicio) * 1000
            return {
                "algoritmo": "A*",
                "ruta": camino,
                "distancia_km": round(g, 2),
                "nodos_explorados": nodos_explorados,
                "tiempo_ms": round(tiempo_ms, 4),
                "encontrado": True,
            }

        for vecino, peso in grafo[nodo_actual].items():
            g_nuevo = g + peso
            if vecino not in visitados or visitados[vecino] > g_nuevo:
                h_vecino = heuristica(vecino, destino)
                f_nuevo = g_nuevo + h_vecino
                heapq.heappush(cola, (f_nuevo, g_nuevo, vecino, camino + [vecino]))

    tiempo_ms = (time.perf_counter() - inicio) * 1000
    return {
        "algoritmo": "A*",
        "ruta": [],
        "distancia_km": 0,
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": False,
    }
