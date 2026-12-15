import http.server
import os

BASE = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = path.split('?')[0].split('#')[0].lstrip('/')
        if p in ('', 'manifest.json'):
            return os.path.join(BASE, 'manifest.json')
        p = p.replace(':', '_')
        return os.path.join(BASE, p)

    def log_message(self, format, *args):
        pass

http.server.HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()