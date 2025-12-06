import pytest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app 

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_hello(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello World!"}

def test_square(client):
    response = client.get('/square/5')
    assert response.status_code == 200
    data = response.get_json()
    assert data['Shape'] == 'Square'
    assert data['Area'] == 25

def test_echo(client):
    response = client.get('/echo?arg1=foo&arg2=bar')
    assert response.status_code == 200
    data = response.get_json()
    assert data['arg1'] == 'foo'
    assert data['arg2'] == 'bar'