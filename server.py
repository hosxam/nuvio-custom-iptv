import http.server, os, json, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
STREMIO = 'https://stremio-iptv-szie.onrender.com'

META_MAP = {}
STREAM_MAP = {}
try:
    for m in json.load(open(os.path.join(BASE, 'meta', 'nuvio_custom_mappings.json'), encoding='utf-8')):
        META_MAP[m['id']] = m
    STREAM_MAP = json.load(open(os.path.join(BASE, 'stream', 'nuvio_custom_mappings.json'), encoding='utf-8'))
except:
    pass

def send(self, data, code=200):
    self.send_response(code)
    self.send_header('Content-Type', 'application/json')
    self.send_header('Content-Length', str(len(data)))
    self.end_headers()
    self.wfile.write(data)

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        p = self.path.split('?')[0].split('#')[0].lstrip('/')
        if p.endswith('.json'):
            p = p[:-5]
        key = p.replace(':', '_')
        # 1. Direct file
        full = os.path.join(BASE, key + '.json')
        if os.path.exists(full):
            send(self, open(full, 'rb').read())
            return
        full = os.path.join(BASE, key)
        if os.path.exists(full):
            send(self, open(full, 'rb').read())
            return
        # 2. Mapping lookup
        if p.startswith('meta/'):
            mid = p.split('/', 2)[2]
            if mid in META_MAP:
                send(self, json.dumps(META_MAP[mid]).encode())
                return
        if p.startswith('stream/'):
            mid = p.split('/', 2)[2]
            if mid in STREAM_MAP:
                send(self, json.dumps({"streams": STREAM_MAP[mid]}).encode())
                return
        # 3. Proxy
        try:
            with urllib.request.urlopen(f"{STREMIO}/{p}", timeout=10) as r:
                send(self, r.read())
        except:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass

http.server.HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()