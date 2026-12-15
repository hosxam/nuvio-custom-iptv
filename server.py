from flask import Flask, jsonify, send_from_directory, abort
import os, json

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    return send_from_directory(BASE, 'manifest.json')

@app.route('/manifest.json')
def manifest():
    return send_from_directory(BASE, 'manifest.json')

@app.route('/catalog/<path:rest>')
def catalog(rest):
    path = os.path.join(BASE, 'catalog', rest)
    if not os.path.exists(path):
        abort(404)
    return send_from_directory(os.path.dirname(path), os.path.basename(path))

@app.route('/meta/<path:rest>')
def meta(rest):
    path = os.path.join(BASE, 'meta', rest)
    if not os.path.exists(path):
        abort(404)
    return send_from_directory(os.path.dirname(path), os.path.basename(path))

@app.route('/stream/<path:rest>')
def stream(rest):
    path = os.path.join(BASE, 'stream', rest)
    if not os.path.exists(path):
        abort(404)
    return send_from_directory(os.path.dirname(path), os.path.basename(path))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)