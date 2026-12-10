import argparse,json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse,parse_qs
from .engine import compare,experiment,csv_report
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  u=urlparse(self.path)
  try:
   if u.path=='/':body=Path(__file__).with_name('index.html').read_bytes();mime='text/html; charset=utf-8'
   elif u.path in ('/api/scenario','/api/report.csv'):
    q=parse_qs(u.query)
    seed,heat,fee=(int(q.get(k,[str(v)])[0]) for k,v in [('seed',42),('heat',25),('fee',35)])
    result=compare(seed,heat,fee)
    if u.path=='/api/report.csv':body=csv_report(result).encode('utf-8-sig');mime='text/csv; charset=utf-8'
    else:
     result['experiment']=experiment(heat,fee);body=json.dumps(result).encode();mime='application/json'
   else:self.send_error(404);return
   status=200
  except ValueError as e:body=json.dumps({'error':str(e)}).encode();mime='application/json';status=400
  self.send_response(status);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
def main():
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8002);a=p.parse_args();s=ThreadingHTTPServer(('127.0.0.1',a.port),Handler)
 print(f'FrostShift: http://127.0.0.1:{a.port}',flush=True)
 try:s.serve_forever()
 except KeyboardInterrupt:pass
 finally:s.server_close()
if __name__=='__main__':main()

