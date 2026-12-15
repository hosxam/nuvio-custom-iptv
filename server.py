import http.server
import os
import json

BASE = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path == '/' or path == '/manifest.json':
            return os.path.join(BASE, 'manifest.json')
        if path.startswith('/catalog/'):
            return os.path.join(BASE, 'catalog', path[1:])
        if path.startswith('/meta/'):
            return os.path.join(BASE, 'meta', path[1:])
        if path.startswith('/stream/'):
            return os.path.join(BASE, 'stream', path[1:])
        return os.path.join(BASE, path.lstrip('/'))

    def log_message(self, format, *args):
        pass

http.server.HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()