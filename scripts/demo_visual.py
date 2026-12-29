"""Sirve el ejemplo de raciones en 127.0.0.1 hasta pulsar Ctrl+C."""
import argparse
import asyncio
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import re
import webbrowser

if __package__:
    from . import demo_raciones
else:
    import demo_raciones

DOCS = Path(__file__).resolve().parents[1] / "docs"
ARCHIVOS = {
    "/": ("tfm/demo.html", "text/html; charset=utf-8"),
    "/logo.png": ("marca/logo/sabor-logo-color-400.png", "image/png"),
    "/pan.svg": ("marca/pictogramas/pan.svg", "image/svg+xml"),
    "/cazuela.svg": ("marca/pictogramas/cazuela.svg", "image/svg+xml"),
}


class Demo(BaseHTTPRequestHandler):
    timeout = 2  # Una conexión especulativa del navegador no debe bloquear el servidor.

    def local(self):
        host = f"127.0.0.1:{self.server.server_port}"
        origen = self.headers.get_all("Origin")
        return self.headers.get_all("Host") == [host] and (
            origen == [f"http://{host}"] or (self.command == "GET" and not origen))

    def responder(self, estado, contenido=b"", tipo="text/plain"):
        self.send_response(estado)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(contenido)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "frame-ancestors 'none'")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(contenido)

    def do_GET(self):
        if not self.local():
            return self.responder(403)
        if self.path not in ARCHIVOS:
            return self.responder(404)
        archivo, tipo = ARCHIVOS[self.path]
        try:
            contenido = (DOCS / archivo).read_bytes()
        except OSError:
            return self.responder(404)
        self.responder(200, contenido, tipo)

    def do_POST(self):
        if not self.local() or self.headers.get_all("X-Sabor-Demo") != ["1"]:
            return self.responder(403)
        if "Transfer-Encoding" in self.headers or self.headers.get_all("Content-Length", ["0"]) != ["0"]:
            return self.responder(400)
        ruta = re.fullmatch(r"/probar/([1-9]|[1-3][0-9]|40)", self.path)
        if not ruta:
            return self.responder(404)
        try:
            datos = asyncio.run(asyncio.wait_for(demo_raciones.ejecutar(int(ruta[1])), timeout=45))
            contenido = json.dumps(datos, ensure_ascii=False).encode()
        except Exception:
            return self.responder(500, b'{"error":"No se pudo completar la prueba."}', "application/json")
        self.responder(200, contenido, "application/json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--abrir", action="store_true", help="Abrir la página en el navegador")
    args = parser.parse_args()
    with HTTPServer(("127.0.0.1", 0), Demo) as servidor:
        url = f"http://127.0.0.1:{servidor.server_port}/"
        print(url, flush=True)
        if args.abrir:
            webbrowser.open(url)
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
