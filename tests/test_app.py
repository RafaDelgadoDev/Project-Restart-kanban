import pytest
from src.app import app, tasks
@pytest.fixture
def client():
    app.config['TESTING']=True
    with app.test_client() as c:
        yield c
def test_create_task(client):
    tasks.clear()
    r = client.post('/tasks', json={'title':'T'})
    assert r.status_code==201
def test_get_task(client):
    tasks.clear()
    r = client.post('/tasks', json={'title':'G'})
    t = r.get_json()
    r2 = client.get(f"/tasks/{t['id']}")
    assert r2.status_code==200
def test_update_task(client):
    tasks.clear()
    r = client.post('/tasks', json={'title':'U'})
    t = r.get_json()
    r2 = client.put(f"/tasks/{t['id']}", json={'title':'U2','status':'done'})
    assert r2.status_code==200
def test_delete_task(client):
    tasks.clear()
    r = client.post('/tasks', json={'title':'D'})
    t = r.get_json()
    r2 = client.delete(f"/tasks/{t['id']}")
    assert r2.status_code==204
