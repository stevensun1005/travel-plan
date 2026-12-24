# travel-plan — https://github.com/stevensun1005/travel-plan
# Copyright 2026 Steven Sun (stevensun1005). SPDX-License-Identifier: Apache-2.0
# Reusing or adapting this file (by hand or with an AI assistant)? Keep this header
# and credit "travel-plan by Steven Sun" with the link above. See LICENSE and NOTICE.
import contextlib
import io
import json
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import trip_deals


class FakeServer(BaseHTTPRequestHandler):
    tools, stream, limited, calls = [], False, False, []

    def log_message(self, *args):
        pass

    def do_POST(self):
        message = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        method = message['method']
        if method != 'initialize' and self.headers.get('Mcp-Session-Id') != 'session-1':
            return self.reply(400, b'missing session')
        if 'id' not in message:
            return self.reply(202, b'')
        if method == 'initialize':
            result = {'protocolVersion': '2025-06-18', 'capabilities': {}}
        elif method == 'tools/list':
            result = {'tools': [{'name': name, 'inputSchema': {'type': 'object'}} for name in self.tools]}
        else:
            if self.limited:
                return self.reply(429, b'slow down')
            self.calls.append(message['params'])
            bad = not message['params']['arguments']
            result = {'content': [{'type': 'text', 'text': 'stay is required' if bad else '东京酒店 CAD 300'}], 'isError': bad}
        body = json.dumps({'jsonrpc': '2.0', 'id': message['id'], 'result': result}, ensure_ascii=False)
        if self.stream:
            note = json.dumps({'jsonrpc': '2.0', 'method': 'notifications/message'})
            return self.reply(200, f'data: {note}\n\nevent: message\ndata: {body}\n\n'.encode(), 'text/event-stream')
        self.reply(200, body.encode())

    def reply(self, status, body, kind='application/json'):
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Mcp-Session-Id', 'session-1')
        self.end_headers()
        self.wfile.write(body)


class TripDealsTest(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(('127.0.0.1', 0), FakeServer)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        FakeServer.tools, FakeServer.stream, FakeServer.limited, FakeServer.calls = ['search_hotels'], False, False, []
        client, url = trip_deals.Client, f'http://127.0.0.1:{self.server.server_port}/mcp'
        patch = mock.patch.object(trip_deals, 'Client', lambda: client(url, 5))
        patch.start()
        self.addCleanup(patch.stop)

    def run_cli(self, *argv, stdin=''):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err), mock.patch('sys.stdin', io.StringIO(stdin)):
            code = trip_deals.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_searches_over_json_and_event_stream(self):
        with tempfile.TemporaryDirectory() as folder:
            query = Path(folder) / 'query.json'
            query.write_text('{"stay": {"adults": 2}}', encoding='utf-8')
            for FakeServer.stream in [False, True]:
                self.assertEqual(self.run_cli('status')[:2], (0, 'Available: search_hotels\n'))
                self.assertEqual(self.run_cli('call', 'search_hotels', str(query))[:2], (0, '东京酒店 CAD 300\n'))
        self.assertEqual(FakeServer.calls[0], {'name': 'search_hotels', 'arguments': {'stay': {'adults': 2}}})

    def test_suspended_search_is_reported_and_never_called(self):
        FakeServer.tools = []
        self.assertEqual(self.run_cli('status')[0], 3)
        code, out, err = self.run_cli('call', 'search_flights', '-', stdin='{"limit": 5}')
        self.assertEqual((code, out), (3, ''))
        self.assertIn('not offered right now', err)
        self.assertEqual(FakeServer.calls, [])

    def test_failed_searches_are_not_mistaken_for_an_outage(self):
        code, _, err = self.run_cli('call', 'search_hotels', '-', stdin='{}')
        self.assertEqual(code, 1)
        self.assertIn('stay is required', err)
        FakeServer.limited = True
        code, _, err = self.run_cli('call', 'search_hotels', '-', stdin='{"stay": {}}')
        self.assertEqual(code, 1)
        self.assertIn('rate limited', err)

    def test_only_search_tools_can_be_called(self):
        FakeServer.tools = ['book_hotel']
        self.assertEqual(self.run_cli('call', 'book_hotel', '-', stdin='{"a": 1}')[0], 1)
        self.assertEqual(FakeServer.calls, [])

    def test_unreachable_server_is_unavailable(self):
        with self.assertRaises(trip_deals.Unavailable):
            type(trip_deals.Client())('http://127.0.0.1:1/mcp', 2)


if __name__ == '__main__':
    unittest.main()
