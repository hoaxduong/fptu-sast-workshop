import pytest

from portal import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(
        {
            "TESTING": True,
            "WTF_CSRF_ENABLED": False,
            "DATABASE": str(tmp_path / "test.sqlite"),
        }
    )
    return app.test_client()


@pytest.fixture
def sign_in(client):
    def _sign_in(user_id):
        response = client.post("/login", data={"user_id": user_id, "password": user_id})
        assert response.status_code == 302
        return client

    return _sign_in
