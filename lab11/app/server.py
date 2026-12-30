from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import json, os, socket
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/health", "/advisory", "/advisory?district=Multan"):
            self.send_error(404); return
        payload={"status":"ok","server":socket.gethostname(),"district":"Multan",
                 "advisory":"Example demonstration response only; consult verified local agricultural guidance.",
                 "source":"lab demonstration data"}
        body=json.dumps(payload).encode()
        self.send_response(200);self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
    def log_message(self,fmt,*args): print("%s - %s"%(self.address_string(),fmt%args))
port=int(os.getenv("PORT","8000"))
print(f"Listening on 0.0.0.0:{port}")
ThreadingHTTPServer(("0.0.0.0",port),Handler).serve_forever()
