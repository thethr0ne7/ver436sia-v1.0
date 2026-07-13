from __future__ import annotations
import io, logging
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pypdf import PdfReader
from app.ingestion_engine import IngestionEngine
from app.models import AnalyzeRequest, AnalyzeResponse
from app.orchestrator import Ver436SIAOrchestrator
from app.reality_layer import RealityLayer
logging.basicConfig(level=logging.INFO)
log=logging.getLogger('ver436sia')
ROOT=Path(__file__).resolve().parent.parent; UI=ROOT/'ui'; INDEX=UI/'index.html'
reality=RealityLayer(); ingestion=IngestionEngine(); orchestrator=Ver436SIAOrchestrator(reality)
@asynccontextmanager
async def lifespan(app):
    try: reality.process_stream(ingestion.get_all_streams())
    except Exception: log.exception('bootstrap failed')
    yield
app=FastAPI(title='VER436SIA AGENT OS',version='1.0.0-github-test',description='Runnable GitHub test build',lifespan=lifespan)
app.mount('/ui',StaticFiles(directory=str(UI),html=True),name='ui')
@app.get('/',include_in_schema=False)
def home(): return FileResponse(INDEX)
@app.get('/health')
def health(): return {'status':'ok','system':'VER436SIA AGENT OS','version':app.version,'ui':'/','docs':'/docs'}
@app.post('/analyze/text',response_model=AnalyzeResponse)
def analyze_text(req:AnalyzeRequest):
    try: return AnalyzeResponse(**orchestrator.run(req.text))
    except Exception as e: log.exception('analysis failed'); raise HTTPException(500,'Analysis failed') from e
@app.post('/analyze/file',response_model=AnalyzeResponse)
async def analyze_file(file:UploadFile=File(...)):
    content=await file.read(); name=(file.filename or '').lower()
    if len(content)>10*1024*1024: raise HTTPException(413,'Maximum file size is 10 MB')
    try:
        if name.endswith('.pdf'): text='\n'.join(p.extract_text() or '' for p in PdfReader(io.BytesIO(content)).pages)
        elif name.endswith('.txt'): text=content.decode('utf-8',errors='replace')
        else: raise HTTPException(400,'Only PDF and TXT are supported')
    except HTTPException: raise
    except Exception as e: raise HTTPException(400,'Could not read file') from e
    if not text.strip(): raise HTTPException(400,'The file contains no extractable text')
    return AnalyzeResponse(**orchestrator.run(text))
