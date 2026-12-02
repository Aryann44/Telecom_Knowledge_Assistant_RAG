from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from app.rag import answer, load_documents

ROOT=Path(__file__).resolve().parents[1]
app=FastAPI(title='Telecom Knowledge Assistant - Offline RAG Demo', version='1.0.0')

class QueryRequest(BaseModel):
    question: str

@app.get('/', response_class=HTMLResponse)
def home():
    return (ROOT/'index.html').read_text(encoding='utf-8')

@app.get('/api/health')
def health():
    return {'status':'ok','documents_loaded':len(load_documents())}

@app.post('/api/query')
def query(req: QueryRequest):
    if not req.question.strip(): raise HTTPException(400,'Question cannot be empty')
    return answer(req.question.strip())

@app.post('/api/upload')
def upload(file: UploadFile=File(...)):
    if not file.filename or Path(file.filename).suffix.lower() not in {'.txt','.md'}:
        raise HTTPException(400,'Upload a .txt or .md file only')
    target=ROOT/'data'/Path(file.filename).name
    target.parent.mkdir(exist_ok=True)
    content=file.file.read()
    try: text=content.decode('utf-8')
    except UnicodeDecodeError: raise HTTPException(400,'File must be UTF-8 text')
    target.write_text(text,encoding='utf-8')
    return {'message':f'Added {target.name}. New document is available immediately.','filename':target.name}
