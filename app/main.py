from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from app.graph import graph
app=FastAPI(title='Multi-Agent Research Assistant')
class Request(BaseModel):
    question: str = Field(min_length=1,max_length=4000)
@app.post('/research')
async def research(req:Request):
    try: return (await graph.ainvoke({'question':req.question}))['result']
    except Exception: raise HTTPException(502,'Research failed. Check model credentials and service configuration.')
@app.get('/',response_class=HTMLResponse)
def home():
    return '''<!doctype html><html><meta charset=utf-8><title>Research Assistant</title><style>body{background:#101827;color:#e2e8f0;font:16px system-ui;max-width:900px;margin:60px auto;padding:20px}textarea,pre{box-sizing:border-box;width:100%;padding:18px;background:#1e293b;color:inherit;border:1px solid #475569;border-radius:10px}button{padding:12px 24px;background:#6366f1;color:white;border:0;border-radius:8px}pre{white-space:pre-wrap;overflow-wrap:anywhere}</style><h1>Multi-Agent Research Assistant</h1><p>SQL · Web extraction · Document retrieval</p><form id=f><textarea id=q rows=5 placeholder="Ask a research question" required></textarea><p><button id=b>Run research</button></p></form><h2>Results and agent evidence</h2><pre id=o>Ready.</pre><script>f.onsubmit=async e=>{e.preventDefault();b.disabled=true;o.textContent='Researching…';try{let r=await fetch('/research',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:q.value})});o.textContent=JSON.stringify(await r.json(),null,2)}catch(e){o.textContent=String(e)}finally{b.disabled=false}}</script></html>'''
