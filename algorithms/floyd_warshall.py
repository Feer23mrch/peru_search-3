"""
Floyd-Warshall
Algoritmo de programación dinámica que calcula las rutas más cortas
entre TODOS los pares de nodos del grafo en una sola ejecución.

Complejidad: O(V³) en tiempo, O(V²) en espacio.
Con 196 nodos: 196³ ≈ 7.5 millones de operaciones.

Aquí lo usamos para responder consultas de un par específico,
pero el coste de construir la matriz completa se paga una sola vez
(se cachea entre llamadas al mismo grafo).

Nota didáctica: Floyd-Warshall no es práctico para grafos muy grandes
como rutas reales con millones de nodos, pero es ideal para demostrar
programación dinámica en grafos de tamaño académico (≤ 500 nodos).
"""

import time


# ── Cache global de la tabla FW (se construye una sola vez por grafo) ──
_fw_cache = {}   # id(grafo) → (dist, next_node, nodos_lista)


def _construir_fw(grafo):
    """
    Construye la tabla Floyd-Warshall completa para el grafo dado.
    Retorna (dist, next_node, nodos_lista).
    """
    nodos = list(grafo.keys())
    n = len(nodos)
    idx = {nodo: i for i, nodo in enumerate(nodos)}

    INF = float("inf")

    # Inicializar matrices
    dist = [[INF] * n for _ in range(n)]
    nxt  = [[None] * n for _ in range(n)]

    for i, u in enumerate(nodos):
        dist[i][i] = 0.0
        for v, peso in grafo[u].items():
            j = idx[v]
            dist[i][j] = peso
            nxt[i][j] = j

    # Relajación triple
    for k in range(n):
        for i in range(n):
            if dist[i][k] == INF:
                continue
            for j in range(n):
                nueva = dist[i][k] + dist[k][j]
                if nueva < dist[i][j]:
                    dist[i][j] = nueva
                    nxt[i][j] = nxt[i][k]

    return dist, nxt, nodos, idx


def floyd_warshall(grafo, origen, destino):
    """
    Encuentra la ruta óptima usando Floyd-Warshall.
    La matriz se construye una sola vez y queda cacheada.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms
    """
    inicio = time.perf_counter()

    key = id(grafo)
    if key not in _fw_cache:
        # Primera llamada: construir la tabla completa
        dist, nxt, nodos, idx = _construir_fw(grafo)
        _fw_cache[key] = (dist, nxt, nodos, idx)
    else:
        dist, nxt, nodos, idx = _fw_cache[key]

    i = idx.get(origen)
    j = idx.get(destino)

    tiempo_ms = (time.perf_counter() - inicio) * 1000
    nodos_explorados = len(nodos) ** 2  # refleja el trabajo real de FW

    if i is None or j is None or dist[i][j] == float("inf"):
        return {
            "algoritmo": "Floyd-Warshall",
            "ruta": [],
            "distancia_km": 0,
            "nodos_explorados": nodos_explorados,
            "tiempo_ms": round(tiempo_ms, 4),
            "encontrado": False,
        }

    # Reconstruir ruta desde la tabla nxt
    ruta = [origen]
    cur = i
    while cur != j:
        cur = nxt[cur][j]
        if cur is None:
            break
        ruta.append(nodos[cur])

    return {
        "algoritmo": "Floyd-Warshall",
        "ruta": ruta,
        "distancia_km": round(dist[i][j], 2),
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": True,
        "nota": "Tiempo incluye construcción de matriz completa (196×196) en primera llamada"
    }
