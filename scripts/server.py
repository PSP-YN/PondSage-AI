#!/usr/bin/env python3
"""Local development server for PondSage AI."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
from pondsage_core import analyze
ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / 'web'
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path in ('/', '/index.html'):
            f=WEB/'index.html'; self._send(200, f.read_bytes(), 'text/html; charset=utf-8')
        elif self.path == '/health': self._send(200, b'{"ok":true,"service":"PondSage AI"}', 'application/json')
        else: self._send(404,b'Not found','text/plain')
    def do_POST(self):
        if self.path != '/api/analyze': return self._send(404,b'{"error":"not found"}','application/json')
        try:
            n=int(self.headers.get('Content-Length','0'))
            if n<=0 or n>20000: raise ValueError('Request size invalid')
            payload=json.loads(self.rfile.read(n))
            if not isinstance(payload,dict): raise ValueError('Expected JSON object')
            result=analyze(payload)
            self._send(200,json.dumps(result,ensure_ascii=False).encode(),'application/json')
        except Exception as e:
            self._send(400,json.dumps({'error':str(e)}).encode(),'application/json')
    def log_message(self, fmt, *args): print('[http]', fmt % args)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('--host',default='127.0.0.1'); p.add_argument('--port',type=int,default=8765); a=p.parse_args()
    print(f'PondSage AI running at http://{a.host}:{a.port}')
    ThreadingHTTPServer((a.host,a.port),Handler).serve_forever()
