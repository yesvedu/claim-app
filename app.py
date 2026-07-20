import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler


def main() -> None:
    port = int(os.environ.get("PORT", 8000))
    directory = os.path.dirname(os.path.abspath(__file__))

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=directory, **kwargs)

    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(f"Serving static files at http://0.0.0.0:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
