"""
Runner principal: ejecuta todos los algoritmos y retorna métricas comparativas.
"""

from data.grafo import construir_grafo
from algorithms.dfs import dfs
from algorithms.bfs import bfs
from algorithms.greedy import greedy
from algorithms.astar import astar
from algorithms.genetico import genetico
from algorithms.dijkstra import dijkstra
from algorithms.bidireccional import bidireccional
from algorithms.ida_star import ida_star
from algorithms.floyd_warshall import floyd_warshall

_GRAFO = None

ALGORITMOS = {
    "dfs":            dfs,
    "bfs":            bfs,
    "greedy":         greedy,
    "astar":          astar,
    "genetico":       genetico,
    "dijkstra":       dijkstra,
    "bidireccional":  bidireccional,
    "idastar":        ida_star,
    "floydwarshall":  floyd_warshall,
}

ORDEN_DEFAULT = ["dfs", "bfs", "greedy", "astar", "genetico",
                 "dijkstra", "bidireccional", "idastar", "floydwarshall"]


def get_grafo():
    global _GRAFO
    if _GRAFO is None:
        # K=6: cada provincia conecta con sus 6 vecinas más cercanas.
        # Genera rutas realistas con múltiples saltos en lugar de salto directo.
        _GRAFO = construir_grafo(k_vecinos=6)
    return _GRAFO


def ejecutar_todos(origen, destino):
    grafo = get_grafo()
    resultados = []
    for key in ORDEN_DEFAULT:
        fn = ALGORITMOS[key]
        try:
            resultados.append(fn(grafo, origen, destino))
        except Exception as e:
            resultados.append({
                "algoritmo": fn.__name__,
                "error": str(e),
                "encontrado": False,
                "ruta": [], "distancia_km": 0,
                "nodos_explorados": 0, "tiempo_ms": 0,
            })
    return resultados


def ejecutar_uno(origen, destino, algoritmo, grafo_obj=None):
    grafo = grafo_obj or get_grafo()
    fn = ALGORITMOS.get(algoritmo.lower().replace("-", "").replace("*", "star").replace(" ", ""))
    if fn is None:
        return {"error": f"Algoritmo '{algoritmo}' no reconocido", "encontrado": False}
    return fn(grafo, origen, destino)
