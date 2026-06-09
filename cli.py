"""
cli.py — Comparación de algoritmos desde la terminal.

Uso:
  python cli.py                          # menú interactivo
  python cli.py Lima Cusco               # ruta directa, todos los algoritmos
  python cli.py Lima Cusco --alg astar   # solo un algoritmo
  python cli.py --experimentos           # corre los 4 casos predefinidos
  python cli.py --listar                 # muestra todas las provincias
"""

import sys
import argparse

# ── Setup path ────────────────────────────────────────────────
import os
sys.path.insert(0, os.path.dirname(__file__))

from data.provincias import PROVINCIAS
from data.grafo import construir_grafo
from runner import ejecutar_todos, ejecutar_uno
from reporte import imprimir_reporte

# Colores ANSI básicos
R     = "\033[0m"
BOLD  = "\033[1m"
CYAN  = "\033[96m"
GREEN = "\033[92m"
YELLOW= "\033[93m"
GRAY  = "\033[90m"
WHITE = "\033[97m"
RED   = "\033[91m"

ALGORITMOS_VALIDOS = ["dfs", "bfs", "greedy", "bidireccional", "astar", "idastar", "dijkstra", "genetico", "floydwarshall"]

CASOS_EXPERIMENTO = [
    ("Lima",    "Cusco"),
    ("Piura",   "Tacna"),
    ("Tumbes",  "Tambopata"),
    ("Maynas",  "Mariscal Nieto"),
]


def listar_provincias():
    provincias = sorted(PROVINCIAS.keys())
    print(f"\n{BOLD}{CYAN}  Provincias disponibles ({len(provincias)}){R}\n")
    cols = 3
    for i in range(0, len(provincias), cols):
        fila = provincias[i:i+cols]
        print("  " + "   ".join(f"{GRAY}{i+j+1:>3}.{R} {WHITE}{p:<25}{R}" for j, p in enumerate(fila)))
    print()


def menu_interactivo(grafo):
    print(f"\n{BOLD}{CYAN}╔══════════════════════════════════════════╗")
    print(f"║   Búsqueda en Grafo — Perú  (196 nodos) ║")
    print(f"╚══════════════════════════════════════════╝{R}\n")

    # Origen
    while True:
        origen = input(f"  {BOLD}Origen{R}  (Enter para 'Lima'): ").strip() or "Lima"
        if origen in PROVINCIAS:
            break
        # Búsqueda parcial
        matches = [p for p in PROVINCIAS if origen.lower() in p.lower()]
        if matches:
            print(f"  {YELLOW}No encontrado. ¿Quisiste decir?{R}")
            for m in matches[:5]:
                print(f"    {GRAY}→{R} {m}")
        else:
            print(f"  {RED}'{origen}' no existe en el grafo.{R}")

    # Destino
    while True:
        destino = input(f"  {BOLD}Destino{R} (Enter para 'Cusco'): ").strip() or "Cusco"
        if destino in PROVINCIAS:
            if destino != origen:
                break
            print(f"  {RED}Destino debe ser diferente al origen.{R}")
        else:
            matches = [p for p in PROVINCIAS if destino.lower() in p.lower()]
            if matches:
                print(f"  {YELLOW}No encontrado. ¿Quisiste decir?{R}")
                for m in matches[:5]:
                    print(f"    {GRAY}→{R} {m}")
            else:
                print(f"  {RED}'{destino}' no existe en el grafo.{R}")

    # Algoritmos
    print(f"\n  {BOLD}Algoritmos disponibles:{R}")
    for i, a in enumerate(ALGORITMOS_VALIDOS, 1):
        print(f"    {GRAY}{i}.{R} {WHITE}{a}{R}")
    print(f"    {GRAY}0.{R} {WHITE}Todos{R}")

    sel = input(f"\n  Selecciona (0-5, Enter = todos): ").strip()
    if sel == "0" or sel == "":
        algs = ALGORITMOS_VALIDOS
    else:
        try:
            idx = int(sel) - 1
            if 0 <= idx < len(ALGORITMOS_VALIDOS):
                algs = [ALGORITMOS_VALIDOS[idx]]
            else:
                algs = ALGORITMOS_VALIDOS
        except ValueError:
            algs = [a for a in sel.split(",") if a.strip() in ALGORITMOS_VALIDOS] or ALGORITMOS_VALIDOS

    return origen, destino, algs


def correr_busqueda(grafo, origen, destino, algs):
    print(f"\n  {GRAY}Ejecutando {', '.join(algs)} ...{R}")
    resultados = [ejecutar_uno(grafo_obj=grafo, origen=origen, destino=destino, algoritmo=a) for a in algs]

    # Agregar coordenadas (no necesario en CLI, pero mantiene interfaz compatible)
    imprimir_reporte(origen, destino, resultados)
    return resultados


def correr_experimentos(grafo):
    print(f"\n{BOLD}{CYAN}  ⚗  CASOS DE EXPERIMENTO PREDEFINIDOS{R}\n")
    for origen, destino in CASOS_EXPERIMENTO:
        resultados = ejecutar_todos(origen, destino)
        imprimir_reporte(origen, destino, resultados)

        resp = input(f"  {GRAY}[Enter] siguiente caso, [q] salir: {R}").strip().lower()
        if resp == "q":
            break


def main():
    parser = argparse.ArgumentParser(
        description="Comparación de algoritmos de búsqueda sobre el grafo del Perú"
    )
    parser.add_argument("origen",  nargs="?", help="Provincia de origen")
    parser.add_argument("destino", nargs="?", help="Provincia de destino")
    parser.add_argument("--alg",   help="Algoritmo específico: dfs|bfs|greedy|astar|genetico")
    parser.add_argument("--experimentos", action="store_true", help="Corre los 4 casos predefinidos")
    parser.add_argument("--listar", action="store_true", help="Lista todas las provincias")
    args = parser.parse_args()

    if args.listar:
        listar_provincias()
        return

    print(f"\n{GRAY}  Construyendo grafo de {len(PROVINCIAS)} provincias...{R}", end="", flush=True)
    grafo = construir_grafo()
    print(f" {GREEN}listo{R}")

    if args.experimentos:
        correr_experimentos(grafo)
        return

    if args.origen and args.destino:
        origen  = args.origen
        destino = args.destino
        if origen not in PROVINCIAS:
            print(f"{RED}Error: '{origen}' no es una provincia válida.{R}")
            sys.exit(1)
        if destino not in PROVINCIAS:
            print(f"{RED}Error: '{destino}' no es una provincia válida.{R}")
            sys.exit(1)
        algs = [args.alg] if args.alg and args.alg in ALGORITMOS_VALIDOS else ALGORITMOS_VALIDOS
    else:
        origen, destino, algs = menu_interactivo(grafo)

    resultados = [ejecutar_uno(grafo_obj=grafo, origen=origen, destino=destino, algoritmo=a) for a in algs]
    imprimir_reporte(origen, destino, resultados)

    # Preguntar si quiere otra ruta
    while True:
        resp = input(f"  {GRAY}¿Otra búsqueda? [s/N]: {R}").strip().lower()
        if resp != "s":
            break
        origen, destino, algs = menu_interactivo(grafo)
        resultados = [ejecutar_uno(grafo_obj=grafo, origen=origen, destino=destino, algoritmo=a) for a in algs]
        imprimir_reporte(origen, destino, resultados)


if __name__ == "__main__":
    main()
