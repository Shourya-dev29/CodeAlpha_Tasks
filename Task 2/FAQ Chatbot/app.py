from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json, os, argparse
from core import handle

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=str(Path(__file__).parent),**kwargs)
    def do_POST(self):
        if self.path != '/api':
            self.send_error(404); return
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0 < size <= 16000: raise ValueError('Invalid request size')
            result=handle(json.loads(self.rfile.read(size)))
            status=200
        except (ValueError, KeyError, TypeError) as e:
            result={'error':str(e)}; status=400
        except Exception:
            result={'error':'Service unavailable. Check configuration and network.'}; status=502
        data=json.dumps(result,ensure_ascii=False).encode('utf-8')
        self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--port',type=int,default=8000); args=parser.parse_args()
    print(f'Open http://127.0.0.1:{args.port}',flush=True)
    ThreadingHTTPServer(('127.0.0.1',args.port),Handler).serve_forever()
