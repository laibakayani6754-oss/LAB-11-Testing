
import pytest
from app import app

@pytest.fixture
def client():
    app.testing = True
    return app.test_client()


def test_valid_credits(client):
    response = client.post('/register', json={
        'credits': 15,
        'final_semester': False,
        'advisor_approval': False
    })
    assert response.json['message'] == "Registration successful"


def test_minimum_credits(client):
    response = client.post('/register', json={
        'credits': 12,
        'final_semester': False,
        'advisor_approval': False
    })
    assert response.json['message'] == "Registration successful"


def test_maximum_credits(client):
    response = client.post('/register', json={
        'credits': 18,
        'final_semester': False,
        'advisor_approval': False
    })
    assert response.json['message'] == "Registration successful"


def test_less_than_minimum(client):
    response = client.post('/register', json={
        'credits': 11,
        'final_semester': False,
        'advisor_approval': False
    })
    assert response.json['message'] == "Registration rejected"


def test_final_semester_with_approval(client):
    response = client.post('/register', json={
        'credits': 11,
        'final_semester': True,
        'advisor_approval': True
    })
    assert response.json['message'] == "Registration successful"


def test_final_semester_without_approval(client):
    response = client.post('/register', json={
        'credits': 11,
        'final_semester': True,
        'advisor_approval': False
    })
    assert response.json['message'] == "Registration rejected"


def test_more_than_maximum(client):
    response = client.post('/register', json={
        'credits': 19,
        'final_semester': True,
        'advisor_approval': True
    })
    assert response.json['message'] == "Registration rejected"
