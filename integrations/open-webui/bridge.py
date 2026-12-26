#!/usr/bin/env python3
"""Purili adapter for the Open WebUI External web search provider (Python 3.10+)."""

import argparse
import hmac
import json
import os
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

UPSTREAM = 'https://puri.li/api/search'
MAX_BODY = 16384
MAX_RESPONSE = 2 * 1024 * 1024
MAX_COUNT = 20
MAX_PAGES = 2


def search(query, count):
    results = []
    seen = set()
    for page in range(1, MAX_PAGES + 1):
        data = json.dumps({'q': query, 'page': page}).encode()
        req = Request(UPSTREAM, data=data, headers={'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'Purili-OpenWebUI-Bridge/1.0'})
        with urlopen(req, timeout=10) as response:
            raw = response.read(MAX_RESPONSE + 1)
        if len(raw) > MAX_RESPONSE:
            raise ValueError('Upstream response too large')
        payload = json.loads(raw)
        if not isinstance(payload, dict) or not isinstance(payload.get('results'), list):
            raise ValueError('Invalid upstream response')
        for item in payload['results']:
            if not isinstance(item, dict):
                continue
            link = item.get('url')
            if not isinstance(link, str) or link in seen:
                continue
            try:
                parsed = urlsplit(link)
                if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or parsed.password:
                    continue
            except ValueError:
                continue
            seen.add(link)
            title = item.get('title')
            snippet = item.get('description')
            results.append({'link': link, 'title': title if isinstance(title, str) else None, 'snippet': snippet if isinstance(snippet, str) else None})
            if len(results) >= count:
                return results
        if payload.get('hasNext') is not True:
            break
    return results


class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(15)

    def log_message(self, fmt, *args):
        # Avoid recording search queries, client IPs or authorization headers.
        pass

    def send_json(self, status, value):
        body = json.dumps(value, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        if status == 503:
            self.send_header('Retry-After', '2')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/health':
            self.send_json(200, {'status': 'ok'})
        else:
            self.send_json(404, {'error': 'Not found'})

    def do_POST(self):
        if self.path != '/search':
            self.send_json(404, {'error': 'Not found'})
            return
        token = self.server.token
        if token and not hmac.compare_digest(self.headers.get('Authorization', '').encode(), ('Bearer ' + token).encode()):
            self.send_json(401, {'error': 'Unauthorized'})
            return
        if self.headers.get_content_type() != 'application/json':
            self.send_json(415, {'error': 'Expected application/json'})
            return
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= MAX_BODY:
                raise ValueError('Invalid length')
            body = json.loads(self.rfile.read(length))
            if not isinstance(body, dict):
                raise ValueError('Invalid payload')
            query = body.get('query')
            count = body.get('count', 3)
            if not isinstance(query, str) or not query.strip() or len(query) > 2048:
                raise ValueError('Invalid query')
            if type(count) is not int or count < 1:
                raise ValueError('Invalid count')
        except (ValueError, UnicodeError, socket.timeout):
            self.send_json(400, {'error': 'Expected a non-empty query and a positive integer count'})
            return
        try:
            results = search(query.strip(), min(count, MAX_COUNT))
        except HTTPError as error:
            status = 503 if error.code in (429, 503) else 502
            self.send_json(status, {'error': 'Purili search temporarily unavailable'})
            return
        except (URLError, OSError, ValueError):
            self.send_json(502, {'error': 'Purili search temporarily unavailable'})
            return
        self.send_json(200, results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    token = os.environ.get('PURILI_BRIDGE_TOKEN', '')
    if args.host not in ('127.0.0.1', 'localhost') and len(token) < 24:
        parser.error('Non-loopback bind requires PURILI_BRIDGE_TOKEN of at least 24 characters')
    with HTTPServer((args.host, args.port), Handler) as server:
        server.token = token
        print(f'Purili bridge listening on {args.host}:{args.port}/search', flush=True)
        server.serve_forever()


if __name__ == '__main__':
    main()
