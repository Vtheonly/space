import http.server
import socketserver
import os

PORT = 8004

script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

class DirectoryHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=project_root, **kwargs)

with socketserver.TCPServer(("", PORT), DirectoryHandler) as httpd:
    print(f"Server started from root: '{project_root}'")
    print(f"Serving files on http://localhost:{PORT}")
    print(f"Please open http://localhost:{PORT}/index.html in your browser.")
    httpd.serve_forever()
