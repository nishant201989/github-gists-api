import sys
import os
import pytest

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_get_gists_success(client):
    response = client.get('/octocat')

    assert response.status_code == 200

    data = response.get_json()

    assert isinstance(data, list)

    # Check at least one gist structure
    if len(data) > 0:
        gist = data[0]
        assert "id" in gist
        assert "description" in gist
        assert "url" in gist
        assert "files" in gist


def test_user_not_found(client):
    response = client.get('/thisuserdoesnotexist123456')

    assert response.status_code == 404

    data = response.get_json()

    assert "error" in data
    assert data["error"] == "User not found"