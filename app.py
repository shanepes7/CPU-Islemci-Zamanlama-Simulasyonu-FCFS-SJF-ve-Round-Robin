"""UYB207 - CPU çizelgeleme simülasyonu. Python 3 standart kütüphanesi."""
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import threading
import webbrowser
import argparse


def simulate(processes, quantum, algorithm):
    """FCFS, kesmesiz SJF ve Round Robin; zaman birimi tamsayıdır."""
    if not 1 <= len(processes) <= 10 or type(quantum) is not int or not 1 <= quantum <= 100:
        raise ValueError('1-10 süreç ve 1-100 arası kuantum giriniz.')
    if algorithm not in ('FCFS', 'SJF', 'RR'):
        raise ValueError('Geçersiz algoritma.')
    jobs = []
    for i, p in enumerate(processes):
        a, b = p['arrival'], p['burst']
        if type(a) is not int or type(b) is not int or not (0 <= a <= 100 and 1 <= b <= 100):
            raise ValueError('Geliş zamanı 0-100, işlem süresi 1-100 arası tamsayı olmalıdır.')
        jobs.append({'id': f'P{i+1}', 'index': i, 'arrival': a, 'burst': b, 'remaining': b})
    pending = deque(sorted(jobs, key=lambda p: (p['arrival'], p['index'])))
    ready = deque()
    clock = 0
    timeline = []
    completion = {}
    first_start = {}
    def enqueue():
        while pending and pending[0]['arrival'] <= clock:
            ready.append(pending.popleft())
    while pending or ready:
        enqueue()
        if not ready:
            next_time = pending[0]['arrival']
            timeline.append({'id': 'Boş', 'start': clock, 'end': next_time})
            clock = next_time
            continue
        if algorithm == 'SJF':
            p = min(ready, key=lambda j: (j['burst'], j['arrival'], j['index']))
            ready.remove(p)
        else:
            p = ready.popleft()
        first_start.setdefault(p['id'], clock)
        duration = min(quantum, p['remaining']) if algorithm == 'RR' else p['remaining']
        timeline.append({'id': p['id'], 'start': clock, 'end': clock + duration})
        clock += duration
        p['remaining'] -= duration
        enqueue()  # Kuantum boyunca gelenler, yarım kalan süreçten önce kuyruğa girer.
        if p['remaining']:
            ready.append(p)
        else:
            completion[p['id']] = clock
    rows = []
    for p in jobs:
        finish = completion[p['id']]
        turnaround = finish - p['arrival']
        rows.append({'id': p['id'], 'arrival': p['arrival'], 'burst': p['burst'],
                     'finish': finish, 'turnaround': turnaround,
                     'waiting': turnaround - p['burst'], 'response': first_start[p['id']] - p['arrival']})
    averages = {metric: sum(p[metric] for p in rows) / len(rows)
                for metric in ('waiting', 'turnaround', 'response')}
    return {'algorithm': algorithm, 'timeline': timeline, 'rows': rows, 'averages': averages,
            'duration': clock, 'utilization': sum(p['burst'] for p in jobs) / clock * 100}


def run_all(processes, quantum):
    return [simulate(processes, quantum, alg) for alg in ('FCFS', 'SJF', 'RR')]


class Handler(BaseHTTPRequestHandler):
    def send(self, data, mime, status=200):
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ('/', '/index.html'):
            self.send(Path(__file__).with_name('index.html').read_bytes(), 'text/html; charset=utf-8')
        else:
            self.send(b'Not found', 'text/plain', 404)

    def do_POST(self):
        if self.path != '/api/simulate':
            self.send(b'Not found', 'text/plain', 404)
            return
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if length > 50000:
                raise ValueError('Girdi çok büyük.')
            data = json.loads(self.rfile.read(length))
            result = run_all(data['processes'], data['quantum'])
            self.send(json.dumps({'results': result}, ensure_ascii=False).encode(), 'application/json; charset=utf-8')
        except (ValueError, TypeError, KeyError, OverflowError) as e:
            self.send(json.dumps({'error': str(e)}, ensure_ascii=False).encode(), 'application/json; charset=utf-8', 400)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='CPU çizelgeleme simülasyonu')
    parser.add_argument('--port', type=int, default=8000)
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    url = f'http://127.0.0.1:{args.port}'
    server = ThreadingHTTPServer(('127.0.0.1', args.port), Handler)
    print(f'Simülasyon hazır: {url}\nDurdurmak için Ctrl+C.', flush=True)
    if not args.no_browser:
        threading.Timer(0.3, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
