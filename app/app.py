from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit
import json
import os
import hmac

ADMIN_TOKEN = os.getenv("SECURESHOP_ADMIN_TOKEN")

class Shop(BaseHTTPRequestHandler):

    def version_string(self):
        return "SecureShop"

    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'; form-action 'none'; base-uri 'none'")
        super().end_headers()

    def respond(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))

        if status == 401:
            self.send_header("WWW-Authenticate", "Bearer")

        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):

        path = urlsplit(self.path).path

        if path == "/":
            self.respond(200, {"message": "Welcome to SecureShop"})

        elif path == "/api/products":
            self.respond(200, [
                {"id": 1, "name": "Laptop", "price": 1000},
                {"id": 2, "name": "Phone", "price": 500}
            ])

        elif path == "/api/admin":

            authorization = self.headers.get("Authorization", "")

            if ADMIN_TOKEN and hmac.compare_digest(
                authorization.encode(),
                f"Bearer {ADMIN_TOKEN}".encode()
            ):
                self.respond(200, {
                    "total_customers": 500,
                    "revenue": 25000
                })
            else:
                self.respond(401, {"error": "Unauthorized"})

        else:
            self.respond(404, {"error": "Not Found"})

HTTPServer(("127.0.0.1", 8005), Shop).serve_forever()
