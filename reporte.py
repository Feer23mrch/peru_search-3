"""
Reporte comparativo en terminal con colores ANSI.
Se imprime automáticamente cada vez que se ejecuta una búsqueda desde el servidor
o manualmente desde cli.py.
"""

# ── Códigos ANSI ─────────────────────────────────────────────
R  = "\033[0m"       # Reset
B  = "\033[1m"       # Bold
DIM = "\033[2m"      # Dim

# Colores de fondo para cada algoritmo
ALG_FG = {
    "DFS":      "\033[91m",   # Rojo brillante
    "BFS":      "\033[94m",   # Azul brillante
    "Greedy":   "\033[93m",   # Amarillo
    "A*":       "\033[92m",   # Verde brillante
    "Genético": "\033[95m",   # Magenta
}

GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
GRAY   = "\033[90m"
BOLD   = "\033[1m"


def _color(alg):
    return ALG_FG.get(alg, WHITE)


def _bar(value, max_val, width=18, color=""):
    if max_val == 0:
        filled = 0
    else:
        filled = int((value / max_val) * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"{color}{bar}{R}"


def _best_marker(is_best):
    return f" {GREEN}★{R}" if is_best else "  "


def imprimir_reporte(origen, destino, resultados):
    """
    Imprime en terminal una tabla comparativa con colores,
    barras de progreso y marcador del algoritmo más eficiente.
    """
    validos = [r for r in resultados if r.get("encontrado")]
    if not validos:
        print(f"\n{YELLOW}⚠  No se encontraron rutas para {origen} → {destino}{R}\n")
        return

    # Calcular mínimos
    min_dist   = min(r["distancia_km"]    for r in validos)
    min_time   = min(r["tiempo_ms"]       for r in validos)
    min_nodos  = min(r["nodos_explorados"] for r in validos)
    max_dist   = max(r["distancia_km"]    for r in validos)
    max_time   = max(r["tiempo_ms"]       for r in validos)
    max_nodos  = max(r["nodos_explorados"] for r in validos)

    ganador = min(validos, key=lambda r: r["distancia_km"])

    ancho = 72
    linea = f"{GRAY}{'─' * ancho}{R}"

    print()
    print(f"{GRAY}{'═' * ancho}{R}")
    print(f"{BOLD}{CYAN}  🗺  BÚSQUEDA EN GRAFO — PERÚ{R}")
    print(f"  {WHITE}{origen}{R}  {GRAY}→{R}  {WHITE}{destino}{R}")
    print(f"{GRAY}{'═' * ancho}{R}")

    # ── Encabezado tabla ──────────────────────────────────────
    print(f"\n  {BOLD}{'ALGORITMO':<14} {'DISTANCIA':>12}  {'TIEMPO':>10}  {'NODOS':>8}  {'SALTOS':>6}{R}")
    print(f"  {linea[5:]}")

    for r in validos:
        alg    = r["algoritmo"]
        dist   = r["distancia_km"]
        time_  = r["tiempo_ms"]
        nodos  = r["nodos_explorados"]
        saltos = len(r.get("ruta", [])) - 1

        c = _color(alg)
        es_ganador = dist == min_dist

        marca_dist  = _best_marker(dist  == min_dist)
        marca_time  = _best_marker(time_ == min_time)
        marca_nodos = _best_marker(nodos == min_nodos)

        prefix = f"{GREEN}▶{R} " if es_ganador else "  "

        print(
            f"{prefix}{c}{BOLD}{alg:<14}{R}"
            f"  {WHITE}{dist:>9.1f} km{R}{marca_dist}"
            f"  {WHITE}{time_:>7.3f} ms{R}{marca_time}"
            f"  {WHITE}{nodos:>6}{R}{marca_nodos}"
            f"  {GRAY}{saltos:>4} saltos{R}"
        )

    print(f"\n  {linea[5:]}")

    # ── Barras de progreso ────────────────────────────────────
    print(f"\n  {BOLD}Distancia (km){R}")
    for r in validos:
        c = _color(r["algoritmo"])
        mk = "★" if r["distancia_km"] == min_dist else " "
        bar = _bar(r["distancia_km"], max_dist, 22, c)
        print(f"  {c}{r['algoritmo']:<14}{R} {bar}  {WHITE}{r['distancia_km']:>8.1f} km{R} {GREEN if mk=='★' else ''}{mk}{R}")

    print(f"\n  {BOLD}Tiempo (ms){R}")
    for r in validos:
        c = _color(r["algoritmo"])
        mk = "★" if r["tiempo_ms"] == min_time else " "
        bar = _bar(r["tiempo_ms"], max_time, 22, c)
        print(f"  {c}{r['algoritmo']:<14}{R} {bar}  {WHITE}{r['tiempo_ms']:>8.3f} ms{R} {GREEN if mk=='★' else ''}{mk}{R}")

    print(f"\n  {BOLD}Nodos explorados{R}")
    for r in validos:
        c = _color(r["algoritmo"])
        mk = "★" if r["nodos_explorados"] == min_nodos else " "
        bar = _bar(r["nodos_explorados"], max_nodos, 22, c)
        print(f"  {c}{r['algoritmo']:<14}{R} {bar}  {WHITE}{r['nodos_explorados']:>8}{R} {GREEN if mk=='★' else ''}{mk}{R}")

    # ── Ganador ───────────────────────────────────────────────
    gc = _color(ganador["algoritmo"])
    print(f"\n{GRAY}{'═' * ancho}{R}")
    print(f"  {GREEN}{BOLD}🏆  MEJOR RUTA:{R}  {gc}{BOLD}{ganador['algoritmo']}{R}")
    print(f"  {GRAY}Distancia:{R} {WHITE}{ganador['distancia_km']} km{R}   "
          f"{GRAY}Tiempo:{R} {WHITE}{ganador['tiempo_ms']} ms{R}   "
          f"{GRAY}Nodos:{R} {WHITE}{ganador['nodos_explorados']}{R}")

    ruta_str = " → ".join(ganador.get("ruta", []))
    # Recortar si es muy larga
    if len(ruta_str) > 65:
        ruta_str = ruta_str[:62] + "..."
    print(f"  {GRAY}Ruta:{R}  {CYAN}{ruta_str}{R}")

    print(f"{GRAY}{'═' * ancho}{R}\n")
