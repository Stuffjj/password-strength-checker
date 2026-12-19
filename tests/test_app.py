
import pytest

from app import app
from database.models import db, PasswordAnalysis


@pytest.fixture
def client(tmp_path):
    test_db = tmp_path / "test_password_checker.db"

    app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{test_db.as_posix()}"
    )

    with app.app_context():
        db.engine.dispose()
        db.create_all()

    with app.test_client() as test_client:
        yield test_client

    with app.app_context():
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_about_page(client):
    response = client.get("/about")
    assert response.status_code == 200


def test_history_page(client):
    response = client.get("/history")
    assert response.status_code == 200


def test_analyze_empty_password(client):
    response = client.post("/analyze", json={"password": ""})

    assert response.status_code == 400
    assert response.json["error"] == "Please enter a password."


def test_analyze_valid_password(client):
    response = client.post(
        "/analyze",
        json={"password": "BlueSky!River92"}
    )

    assert response.status_code == 200
    assert response.json["strength"] == "Very Strong"
    assert response.json["score"] == 4


def test_analysis_saved_without_password(client):
    client.post(
        "/analyze",
        json={"password": "password123"}
    )

    with app.app_context():
        record = PasswordAnalysis.query.first()

        assert record is not None
        assert record.strength == "Very Weak"
        assert record.common_password is True
        assert "password" not in PasswordAnalysis.__table__.columns
