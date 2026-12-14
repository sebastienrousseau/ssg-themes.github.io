# SPDX-License-Identifier: MIT
"""Local-only demo of Avela's assistant endpoint; it does not call an AI model."""
import json
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SITE = Path('public/avela').resolve()


class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != '/api/ask':
            self.send_error(404)
            return
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= 4096:
                raise ValueError('invalid length')
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict) or not isinstance(payload.get('question'), str) or not payload['question'].strip():
                raise ValueError('missing question')
        except (ValueError, UnicodeDecodeError):
            self.send_error(400, 'Expected a JSON question of at most 4096 bytes')
            return
        answer = json.dumps({'answer': 'This is a test response. Connect your own service for generated answers.'}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(answer)))
        self.end_headers()
        self.wfile.write(answer)


def main():
    if not (SITE / 'index.html').is_file():
        raise SystemExit('Build the site into public/avela before starting the demo.')
    port = int(os.environ.get('AVELA_DEMO_PORT', '8000'))
    handler = partial(Handler, directory=str(SITE))
    with ThreadingHTTPServer(('127.0.0.1', port), handler) as server:
        print(f'Local demo: http://127.0.0.1:{port}/', flush=True)
        server.serve_forever()


if __name__ == '__main__':
    main()
