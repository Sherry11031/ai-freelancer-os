import html, sqlite3, pathlib, json
from http.server import BaseHTTPRequestHandler, HTTPServer
ROOT=pathlib.Path(__file__).resolve().parent
class Dashboard(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404); return
        rows=[]
        db=ROOT/"private/crm.sqlite3"
        if db.exists():
            try:
                with sqlite3.connect(db.as_uri()+"?mode=ro",uri=True) as conn:
                    rows=conn.execute("SELECT url,evidence,draft,updated FROM reviews ORDER BY updated DESC LIMIT 100").fetchall()
            except sqlite3.Error: pass
        esc=lambda s:html.escape(str(s))
        cards="".join("<article><h3>"+esc(r[0])+"</h3><pre>"+esc(r[1])+"</pre><p>"+esc(r[2])+"</p><small>"+esc(r[3])+"</small></article>" for r in rows)
        body="""<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AI Freelancer OS</title><style>body{background:#101827;color:#e5eaf4;font:16px system-ui;margin:0}main{max-width:1000px;margin:auto;padding:32px}article,.tile{background:#1e293b;padding:24px;border-radius:12px;margin:12px 0}small{color:#aab8ca}pre,p{white-space:pre-wrap;overflow-wrap:anywhere}h1{font-size:32px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}</style><main><small>PRIVATE WORKSPACE / MANUAL DEPLOYMENT</small><h1>AI Freelancer OS</h1><div class="grid"><div class="tile">Dashboard<br><h2>Online</h2></div><div class="tile">Recent audits<br><h2>"""+str(len(rows))+"""</h2></div><div class="tile">Outreach & deployment<br><h2>Disabled</h2></div></div><h2>Agent status</h2><article>HTML auditor: available for manual runs<br>AI proposals: requires model configuration<br>Client discovery, design, coding and scheduler: pending</article><h2>Recent reviews</h2>"""+(cards or "<article>No audits yet. Add leads to private/leads.csv and run local_agent.py --audit-only.</article>")+"</main></html>"
        data=body.encode()
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(data))); self.send_header("Cache-Control","no-store"); self.send_header("Content-Security-Policy","default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'"); self.end_headers(); self.wfile.write(data)
if __name__=="__main__":
    HTTPServer(("127.0.0.1",8085),Dashboard).serve_forever()
