import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.environ["JWT_SECRET_KEY"] = "test-secret-key-at-least-32-characters"
os.environ["TELEGRAM_BOT_TOKEN"] = ""

import pytest

from app import create_app
from config import Config


@pytest.fixture
def client(tmp_path):
    Config.SQLALCHEMY_DATABASE_URI = f"sqlite:///{tmp_path / 'test.db'}"
    return create_app().test_client()


@pytest.fixture
def login(client):
    def make(phone):
        body = {"name": "User", "phone": phone, "password": "secret123"}
        client.post("/api/auth/register", json=body)
        data = client.post("/api/auth/login", json=body).get_json()
        return data["user"]["id"], {"Authorization": f"Bearer {data['access_token']}"}

    return make
