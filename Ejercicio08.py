from wsgiref.simple_server import make_server
import json

libros = [
    {"id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949}
]
siguiente_id = 2


def app(environ, start_response):
    global siguiente_id

    metodo = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]

    if metodo == "GET" and path == "/libros":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros).encode()]

    if metodo == "POST" and path == "/libros":
        length = int(environ.get("CONTENT_LENGTH", 0))
        body = environ["wsgi.input"].read(length)
        data = json.loads(body)

        nuevo_libro = {
            "id": siguiente_id,
            "titulo": data["titulo"],
            "autor": data["autor"],
            "anio": data["anio"]
        }

        libros.append(nuevo_libro)
        siguiente_id += 1

        start_response("201 Created", [("Content-Type", "application/json")])
        return [json.dumps(nuevo_libro).encode()]

    if metodo == "GET" and path.startswith("/libros/"):
        try:
            libro_id = int(path.split("/")[-1])
        except ValueError:
            start_response("400 Bad Request", [])
            return [b"ID invalido"]

        for libro in libros:
            if libro["id"] == libro_id:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(libro).encode()]

        start_response("404 Not Found", [])
        return [b"Libro no encontrado"]

    start_response("404 Not Found", [])
    return [b"Ruta no encontrada"]

if __name__ == "__main__":
    server = make_server("localhost", 8000, app)
    print("Servidor WSGI corriendo en http://localhost:8000")
    server.serve_forever()


    