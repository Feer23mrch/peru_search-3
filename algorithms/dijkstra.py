"""
Dijkstra
Garantiza la ruta de menor costo real.
Similar a A* pero sin heurística: f(n) = g(n).
Explora más nodos que A* pero siempre encuentra la solución óptima.
"""

import time
import heapq


def dijkstra(grafo, origen, destino):
    """
    Busca la ruta de menor costo usando Dijkstra.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms
    """
    inicio = time.perf_counter()

    # Cola de prioridad: (costo_acumulado, nodo, camino)
    cola = [(0.0, origen, [origen])]
    visitados = {}   # nodo → menor g conocido
    nodos_explorados = 0

    while cola:
        g, nodo_actual, camino = heapq.heappop(cola)

        if nodo_actual in visitados and visitados[nodo_actual] <= g:
            continue
        visitados[nodo_actual] = g
        nodos_explorados += 1

        if nodo_actual == destino:
            tiempo_ms = (time.perf_counter() - inicio) * 1000
            return {
                "algoritmo": "Dijkstra",
                "ruta": camino,
                "distancia_km": round(g, 2),
                "nodos_explorados": nodos_explorados,
                "tiempo_ms": round(tiempo_ms, 4),
                "encontrado": True,
            }

        for vecino, peso in grafo[nodo_actual].items():
            g_nuevo = g + peso
            if vecino not in visitados or visitados[vecino] > g_nuevo:
                heapq.heappush(cola, (g_nuevo, vecino, camino + [vecino]))

    tiempo_ms = (time.perf_counter() - inicio) * 1000
    return {
        "algoritmo": "Dijkstra",
        "ruta": [],
        "distancia_km": 0,
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": False,
    }
