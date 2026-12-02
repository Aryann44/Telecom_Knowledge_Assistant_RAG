from pathlib import Path
import re, math
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
DATA = ROOT / 'data'
DATA.mkdir(exist_ok=True)
TOKEN_RE = re.compile(r"[a-zA-Z0-9_+-]+")


def tokenize(text):
    return [t.lower() for t in TOKEN_RE.findall(text)]


def load_documents():
    docs=[]
    for folder in (DOCS, DATA):
        if not folder.exists(): continue
        for p in folder.rglob('*'):
            if p.is_file() and p.suffix.lower() in {'.txt','.md'}:
                try: text=p.read_text(encoding='utf-8')
                except Exception: continue
                docs.extend(chunk_document(text, p.name))
    return docs


def chunk_document(text, source, chunk_size=900, overlap=150):
    text=text.strip()
    if not text: return []
    chunks=[]
    start=0
    while start < len(text):
        end=min(len(text), start+chunk_size)
        if end < len(text):
            boundary=text.rfind('\n', start, end)
            if boundary > start+chunk_size//2: end=boundary
        chunk=text[start:end].strip()
        if chunk: chunks.append({'source':source,'text':chunk})
        if end>=len(text): break
        start=max(start+1,end-overlap)
    return chunks


def retrieve(query, docs=None, top_k=4):
    docs=docs if docs is not None else load_documents()
    q_tokens=tokenize(query)
    if not q_tokens or not docs: return []
    doc_tokens=[tokenize(d['text']) for d in docs]
    df=Counter(t for toks in doc_tokens for t in set(toks))
    N=len(docs)
    q_counts=Counter(q_tokens)
    scored=[]
    for d,toks in zip(docs,doc_tokens):
        counts=Counter(toks)
        score=0.0
        for term,qf in q_counts.items():
            if counts[term]:
                idf=math.log(1+(N+1)/(df[term]+1))
                score += (1+math.log(counts[term]))*idf*qf
        if score: scored.append((score,d))
    scored.sort(key=lambda x:x[0],reverse=True)
    return [d for _,d in scored[:top_k]]


def answer(query):
    hits=retrieve(query)
    if not hits:
        return {'answer':"I couldn't find relevant information in the available knowledge documents. Try adding a relevant TXT or Markdown file to the docs folder and restart the app.",'sources':[]}
    snippets=[]
    for i,h in enumerate(hits,1):
        snippets.append(f"[{i}] Source: {h['source']}\n{h['text']}")
    # This offline RAG demo returns grounded excerpts and a synthesis prompt-like summary, without claiming LLM generation.
    combined='\n\n'.join(snippets)
    response=("Offline retrieval found these relevant knowledge excerpts. Review them as a grounded reference; "
             "this demo does not use an LLM to generate a free-form answer.\n\n"+combined)
    return {'answer':response,'sources':[h['source'] for h in hits]}
