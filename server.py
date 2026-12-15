import http.server, os, json, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
STREMIO = 'https://stremio-iptv-szie.onrender.com'

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        p = self.path.split('?')[0].split('#')[0].lstrip('/')
        # Strip .json if present
        if p.endswith('.json'):
            p = p[:-5]
        # Map : to _
        p = p.replace(':', '_')
        full = os.path.join(BASE, p)
        if not os.path.exists(full):
            # Try proxy through stremio-iptv-szie
            try:
                url = f"{STREMIO}/{p}"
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
        with open(full, 'rb') as f:
            data = f.read()
        self.send_response(200)
        ct = 'application/json' if p.endswith('.json') else 'application/json'
        self.send_header('Content-Type', ct)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        pass

http.server.HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()