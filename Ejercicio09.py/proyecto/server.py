from wsgiref.simple_server import make_server
import json, os
from urllib.parse import unquote

STATIC_DIR = "static"

equipos = [
    {
        "id": 1,
        "nombre": "Melgar",
        "ciudad": "Arequipa",
        "nivelAtaque": 5,
        "nivelDefensa": 4
    }
]

siguiente_id = 2

def servir_estatico(path):
    file_path = path.lstrip("/")
    full_path = os.path.join(STATIC_DIR, file_path.replace("static/", ""))

    if not os.path.isfile(full_path):
        return None, None

    if full_path.endswith(".html"):
        content_type = "text/html; charset=utf-8"
    elif full_path.endswith(".css"):
        content_type = "text/css"
    elif full_path.endswith(".js"):
        content_type = "application/javascript"
    elif full_path.endswith(".png"):
        content_type = "image/png"
    elif full_path.endswith(".jpg") or full_path.endswith(".jpeg"):
        content_type = "image/jpeg"
    else:
        content_type = "application/octet-stream"

    with open(full_path, "rb") as f:
        return f.read(), content_type


def app(environ, start_response):
    global siguiente_id

    metodo = environ["REQUEST_METHOD"]
    path = unquote(environ["PATH_INFO"])

    if path.startswith("/static/"):
        contenido, tipo = servir_estatico(path)

        if contenido is None:
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"Archivo no encontrado"]

        start_response("200 OK", [("Content-Type", tipo)])
        return [contenido]

    if metodo == "GET" and path == "/":
        contenido, tipo = servir_estatico("/static/index.html")
        start_response("200 OK", [("Content-Type", tipo)])
        return [contenido]

    if metodo == "GET" and path == "/equipos":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(equipos).encode()]

    if metodo == "POST" and path == "/equipos":
        try:
            length = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(length)
            data = json.loads(body)

            equipo = {
                "id": siguiente_id,
                "nombre": data["nombre"],
                "ciudad": data["ciudad"],
                "nivelAtaque": int(data["nivelAtaque"]),
                "nivelDefensa": int(data["nivelDefensa"])
            }

            equipos.append(equipo)
            siguiente_id += 1

            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(equipo).encode()]

        except Exception:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"JSON invalido"]

    if metodo == "GET" and path.startswith("/equipos/"):
        try:
            equipo_id = int(path.split("/")[-1])
        except ValueError:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"ID invalido"]

        for equipo in equipos:
            if equipo["id"] == equipo_id:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(equipo).encode()]

        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"Equipo no encontrado"]

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]

server = make_server("localhost", 8000, app)
print("Servidor corriendo en http://localhost:8000/")
server.serve_forever()