import pytest
from sqlalchemy.exc import IntegrityError
from app.models.quote import Quote
from app.models.user import User

def test_create_quote_with_invalid_user_id_raises_integrity_error(db_session):
    quote = Quote(
        content="A test quote",
        user_id=999999,
        anime_id=1,
        character_name="Killua Zoldyck",
        episode_number=1,
    )

    db_session.add(quote)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()

def test_create_quote_with_valid_user_id(db_session):
    user = User(
        name="killua_test",
        email="killua_test@example.com",
        hashed_password="killua_test123"
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    quote = Quote(
        content="Let's go!",
        user_id=user.id,
        anime_id=1,
        character_name="Killua Zoldyck",
        episode_number=1,
    )

    db_session.add(quote)
    db_session.commit()
    db_session.refresh(quote)

    assert quote.id is not None
    assert quote.user_id == user.id

def test_get_quote_success(client):
    user_data = {
        "name": "get_quote_user",
        "email": "get_quote@example.com",
        "password": "TestPassword123"
    }

    client.post("/auth/register", json=user_data)

    login_response = client.post(
        "/auth/login",
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        }
    )

    access_token = login_response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    quote_data = {
        "content": "Let's go!",
        "anime_id": 11061,
        "character_name": "Killua Zoldyck",
        "episode_number": 1
    }

    create_response = client.post(
        "/quotes/",
        json=quote_data,
        headers=headers
    )

    assert create_response.status_code == 201

    quote_id = create_response.json()["id"]

    response = client.get(f"/quotes/{quote_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == quote_id
    assert data["content"] == quote_data["content"]
    assert data["anime_id"] == quote_data["anime_id"]
    assert data["character_name"] == quote_data["character_name"]
    assert data["episode_number"] == quote_data["episode_number"]

def test_create_quote_with_invalid_data(client):
    user_data = {
        "name": "invalid_quote_user",
        "email": "invalid_quote@example.com",
        "password": "TestPassword123"
    }

    client.post("/auth/register", json=user_data)

    login_response = client.post(
        "/auth/login",
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        }
    )

    access_token = login_response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    quote_data = {
        "content": "Hi", 
        "anime_id": 11061,
        "character_name": "Killua",
        "episode_number": -1 
    }

    response = client.post(
        "/quotes/",
        json=quote_data,
        headers=headers
    )

    assert response.status_code == 422

def test_get_quote_not_found(client):
    response = client.get("/quotes/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Quote not found"

def test_get_quote_invalid_id(client):
    response = client.get("/quotes/abc")

    assert response.status_code == 422