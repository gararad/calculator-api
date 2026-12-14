from http.client import HTTPConnection
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


STATIC_DIR = Path(__file__).resolve().parent / "static"
API_HOST = "127.0.0.1"
API_PORT = 8000
CALCULATOR_ENDPOINTS = {"/add", "/subtract", "/multiply", "/divide"}


class FrontendHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_POST(self):
        if self.path not in CALCULATOR_ENDPOINTS:
            self.send_error(404)
            return

        content_length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(content_length)

        try:
            connection = HTTPConnection(API_HOST, API_PORT, timeout=5)
            connection.request(
                "POST",
                self.path,
                body=body,
                headers={"Content-Type": "application/json"},
            )
            response = connection.getresponse()
            payload = response.read()
            status = response.status
            content_type = response.getheader("Content-Type", "application/json")
        except OSError:
            payload = b'{"detail":"API server is unavailable"}'
            status = 502
            content_type = "application/json"
        finally:
            if "connection" in locals():
                connection.close()

        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 3000), FrontendHandler)
    print("Frontend: http://localhost:3000/")
    server.serve_forever()
