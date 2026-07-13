from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health(): assert client.get('/health').status_code==200
def test_home(): assert client.get('/').status_code==200
def test_analyze():
    r=client.post('/analyze/text',json={'text':'Рост автоматизации производства и цифровых платформ'})
    assert r.status_code==200 and r.json()['fragments']
def test_empty_rejected(): assert client.post('/analyze/text',json={'text':''}).status_code==422
