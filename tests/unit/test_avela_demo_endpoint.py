# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Exercise the packaged local demo's request contract."""
import importlib.util
import io
import json
import unittest
from pathlib import Path

MODULE = Path('themes/avela/examples/assistant_demo.py')
spec = importlib.util.spec_from_file_location('avela_assistant_demo', MODULE)
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


def call_endpoint(body, path='/api/ask'):
    handler = object.__new__(demo.Handler)
    handler.path = path
    handler.headers = {'Content-Length': str(len(body))}
    handler.rfile = io.BytesIO(body)
    handler.wfile = io.BytesIO()
    handler.send_response = lambda status: setattr(handler, 'status', status)
    handler.send_header = lambda *_: None
    handler.end_headers = lambda: None
    handler.send_error = lambda status, *_: setattr(handler, 'status', status)
    handler.do_POST()
    return handler.status, handler.wfile.getvalue()


class DemoEndpointTest(unittest.TestCase):
    def test_returns_fixed_answer_for_question(self):
        status, body = call_endpoint(b'{"question":"How?"}')
        self.assertEqual(status, 200)
        self.assertIn('test response', json.loads(body)['answer'])

    def test_rejects_missing_question_and_unknown_path(self):
        self.assertEqual(call_endpoint(b'{}')[0], 400)
        self.assertEqual(call_endpoint(b'{"question":"test"}', '/other')[0], 404)
        self.assertEqual(call_endpoint(b'x' * 4097)[0], 400)
