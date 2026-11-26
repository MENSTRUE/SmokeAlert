from io import BytesIO
from PIL import Image
from fastapi.testclient import TestClient
from app.main import app
from app.inference.engine import engine


def test_health_ready_and_metadata():
    with TestClient(app) as client:
        assert client.get('/api/v1/health').json()['status'] == 'ok'
        assert isinstance(client.get('/api/v1/ready').json()['ready'], bool)
        info = client.get('/api/v1/model').json()
        assert info['name'] == 'YOLO11n'
        assert info['classes'] == {'0': 'smoke', '1': 'fire'}


def test_not_ready():
    saved = engine.model
    try:
        engine.model = None
        with TestClient(app) as client:
            # TestClient startup may load actual checkpoint; force unavailable after entering
            engine.model = None
            resp = client.post('/api/v1/predict', files={'file': ('a.png', b'abc', 'image/png')})
            assert resp.status_code == 503
    finally:
        engine.model = saved


def test_invalid_file_and_real_contract(monkeypatch):
    class FakeModel:
        pass
    with TestClient(app) as client:
        monkeypatch.setattr(engine, 'model', FakeModel())
        unsupported = client.post('/api/v1/predict', files={'file': ('a.txt', b'abc', 'text/plain')})
        assert unsupported.status_code == 415
        bad = client.post('/api/v1/predict', files={'file': ('a.png', b'bad', 'image/png')})
        assert bad.status_code == 422
        large = client.post('/api/v1/predict', files={'file': ('a.png', b'X'*(10*1024*1024+1), 'image/png')})
        assert large.status_code == 413
        monkeypatch.setattr(engine, 'predict', lambda im: ([{'class_id': 0, 'label': 'smoke', 'confidence': .92, 'box': [10., 20., 50., 70.]}], 15.2))
        im = Image.new('RGB', (80, 90), 'white')
        data = BytesIO(); im.save(data, 'PNG')
        ok = client.post('/api/v1/predict', files={'file': ('a.png', data.getvalue(), 'image/png')})
        assert ok.status_code == 200, ok.text
        result = ok.json()
        assert result['has_smoke'] is True and result['has_fire'] is False
        assert result['detections'][0]['box'] == [10., 20., 50., 70.]
