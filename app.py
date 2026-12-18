import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from calc import add

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"Hello from the cloud! 2 + 3 = {add(2, 3)}".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)

port = int(os.environ.get("PORT", "8000"))
HTTPServer(("0.0.0.0", port), Handler).serve_forever()
