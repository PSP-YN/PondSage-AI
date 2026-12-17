import json
from pathlib import Path
from pondsage_core import analyze
ROOT = Path(__file__).resolve().parents[1]

def respond(start_response, status, body, content_type):
    if isinstance(body, str): body = body.encode()
    start_response(status, [('Content-Type', content_type), ('Cache-Control', 'no-store'), ('Content-Length', str(len(body)))])
    return [body]

def app(environ, start_response):
    path = environ.get('PATH_INFO', '/')
    method = environ.get('REQUEST_METHOD', 'GET')
    if method == 'GET' and path in ('/', '/index.html'):
        return respond(start_response, '200 OK', (ROOT/'index.html').read_bytes(), 'text/html; charset=utf-8')
    if method == 'GET' and path in ('/api/health', '/health'):
        return respond(start_response, '200 OK', '{"ok":true,"service":"PondSage AI"}', 'application/json')
    if method != 'POST' or path not in ('/api/analyze', '/analyze'):
        return respond(start_response, '404 Not Found', '{"error":"not found"}', 'application/json')
    try:
        length = int(environ.get('CONTENT_LENGTH') or 0)
        if length <= 0 or length > 20000: raise ValueError('Request size invalid')
        payload = json.loads(environ['wsgi.input'].read(length))
        if not isinstance(payload, dict): raise ValueError('Expected JSON object')
        body = json.dumps(analyze(payload), ensure_ascii=False)
        return respond(start_response, '200 OK', body, 'application/json; charset=utf-8')
    except Exception as exc:
        return respond(start_response, '400 Bad Request', json.dumps({'error':str(exc)}), 'application/json')
