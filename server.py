"""ALFEN AI preview server. Job data is cached in memory for up to 24 hours."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.request import urlopen, Request
from urllib.error import URLError
from html.parser import HTMLParser
from datetime import datetime, timezone
import json, threading, time

BOARDS = {'stripe':'Stripe', 'reddit':'Reddit'}
cache = {'jobs': [], 'updated_at': None, 'errors': [], 'loading': True}
lock = threading.Lock()
class Text(HTMLParser):
    def __init__(self): super().__init__(); self.parts=[]
    def handle_data(self, text): self.parts.append(text)
def refresh():
    jobs=[]; errors=[]
    for board, company in BOARDS.items():
        try:
            url='https://boards-api.greenhouse.io/v1/boards/'+board+'/jobs?content=true'
            with urlopen(Request(url, headers={'User-Agent':'AlfenAIPreview/1.0'}), timeout=35) as response:
                data=json.load(response)
            for j in data.get('jobs',[]):
                parser=Text(); parser.feed(j.get('content') or ''); description=' '.join(parser.parts)
                jobs.append({'id':str(j.get('id','')), 'title':j.get('title',''), 'company':company, 'location':(j.get('location') or {}).get('name',''), 'url':j.get('absolute_url',''), 'description':description[:20000]})
        except Exception as e:
            errors.append(company+': '+str(e))
    with lock:
        if jobs:
            cache.update(jobs=jobs, updated_at=datetime.now(timezone.utc).isoformat())
        cache.update(errors=errors,loading=False)
def schedule():
    while True:
        refresh(); time.sleep(86400)
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split('?')[0] == '/api/jobs':
            with lock: body=json.dumps(cache).encode()
            self.send_response(200); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
        elif self.path.split('?')[0] in ('/', '/index.html'):
            self.path = '/index.html'
            super().do_GET()
        else:
            self.send_error(404)
if __name__=='__main__':
    threading.Thread(target=schedule,daemon=True).start()
    ThreadingHTTPServer(('0.0.0.0',3000),Handler).serve_forever()
