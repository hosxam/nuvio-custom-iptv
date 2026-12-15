import http.server, os, json, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
STREMIO = 'https://stremio-iptv-szie.onrender.com'

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = path.split('?')[0].split('#')[0].lstrip('/')
        if p in ('', 'manifest.json'):
            return os.path.join(BASE, 'manifest.json')
        return os.path.join(BASE, p.replace(':', '_'))

    def do_GET(self):
        if self.path.startswith('/meta/') or self.path.startswith('/stream/'):
            mid = self.path.split('/')[2].split('.')[0]
            if mid.startswith('nuvio-custom:'):
                # Proxy through stremio-iptv-szie
                try:
                    url = f"{STREMIO}{self.path.split('?')[0]}"
                    with urllib.request.urlopen(url, timeout=10) as r:
                        data = r.read()
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Content-Length', str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                except:
                    self.send_response(404)
                    self.end_headers()
                return
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

    def log_message(self, format, *args):
        pass

http.server.HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()