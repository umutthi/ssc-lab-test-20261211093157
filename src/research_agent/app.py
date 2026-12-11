from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os



class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {
            "/healthz": {
                "status": "ok",
                "agent": "research-agent"
            },
            "/": {
                "name": "Research Agent",
                "message": "The application is running. No model API is required."
            }
        }

        status = 200 if self.path in routes else 404
        payload = json.dumps(
            routes.get(self.path, {"error": "not found"})
        ).encode()

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    print(f"Research Agent listening on port {port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()

# Alternative branch admission test
