"""
Servidor Flask — API REST para el frontend interactivo.

Endpoints:
  GET  /                          → Sirve index.html
  GET  /api/provincias            → Lista de provincias con coordenadas
  POST /api/buscar                → Ejecuta algoritmos seleccionados
  GET  /api/experimentos          → Corre los 5 casos de prueba predefinidos
"""

from flask import Flask, jsonify, request, render_template, send_from_directory
from data.grafo import obtener_coordenadas
from data.provincias import PROVINCIAS
from runner import ejecutar_todos, ejecutar_uno, get_grafo
from reporte import imprimir_reporte
import os

app = Flask(__name__, template_folder="templates", static_folder="static")

# Pre-cargar grafo al arrancar
print("⏳ Construyendo grafo de 196 provincias...")
get_grafo()
print("✅ Grafo listo. Servidor corriendo en http://localhost:5000")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/provincias")
def api_provincias():
    coords = obtener_coordenadas()
    return jsonify({
        "total": len(coords),
        "provincias": list(coords.keys()),
        "coordenadas": coords,
    })


@app.route("/api/buscar", methods=["POST"])
def api_buscar():
    data = request.get_json()
    origen = data.get("origen", "").strip()
    destino = data.get("destino", "").strip()
    algoritmos = data.get("algoritmos", ["dfs", "bfs", "greedy", "astar", "genetico"])

    if not origen or not destino:
        return jsonify({"error": "Origen y destino son requeridos"}), 400
    if origen not in PROVINCIAS:
        return jsonify({"error": f"'{origen}' no es una provincia válida"}), 400
    if destino not in PROVINCIAS:
        return jsonify({"error": f"'{destino}' no es una provincia válida"}), 400
    if origen == destino:
        return jsonify({"error": "Origen y destino deben ser diferentes"}), 400

    grafo = get_grafo()
    resultados = []
    for alg in algoritmos:
        resultado = ejecutar_uno(origen, destino, alg)
        resultado["coordenadas_ruta"] = [
            {"nombre": p, "lat": PROVINCIAS[p][0], "lng": PROVINCIAS[p][1]}
            for p in resultado.get("ruta", [])
            if p in PROVINCIAS
        ]
        resultados.append(resultado)

    # Imprimir reporte comparativo en terminal
    imprimir_reporte(origen, destino, resultados)

    return jsonify({
        "origen": origen,
        "destino": destino,
        "origen_coords": {"lat": PROVINCIAS[origen][0], "lng": PROVINCIAS[origen][1]},
        "destino_coords": {"lat": PROVINCIAS[destino][0], "lng": PROVINCIAS[destino][1]},
        "resultados": resultados,
    })


@app.route("/api/experimentos")
def api_experimentos():
    """Ejecuta los casos de experimento predefinidos."""
    casos = [
        ("Lima", "Cusco"),
        ("Piura", "Tacna"),
        ("Tumbes", "Tambopata"),
        ("Maynas", "Mariscal Nieto"),
    ]

    todos = []
    for origen, destino in casos:
        resultados = ejecutar_todos(origen, destino)
        imprimir_reporte(origen, destino, resultados)
        todos.append({
            "caso": f"{origen} → {destino}",
            "origen": origen,
            "destino": destino,
            "resultados": resultados,
        })

    return jsonify({"experimentos": todos})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
