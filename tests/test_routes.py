from travelplanner import app
from unittest.mock import MagicMock
from multiprocessing import connection
from datetime import date
from decimal import Decimal

def test_home_page():
    with app.test_client() as client:
        response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome" in response.data


def test_about_page():
    with app.test_client() as client:
        response = client.get("/about")

    assert response.status_code == 200
    assert b"About Us" in response.data


def test_budget_page():
    with app.test_client() as client:
        response = client.get("/budget")

    assert response.status_code == 200
    assert b"Search by Budget" in response.data
    assert b"Enter your maximum budget to explore sample destinations." in response.data


def test_budget_search_returns_results(monkeypatch):
    connection = MagicMock()
    cursor = connection.__enter__.return_value.cursor.return_value.__enter__.return_value
    cursor.fetchall.return_value = [("Cork", "Ireland", 250)]
    monkeypatch.setattr("app.routes.psycopg.connect", lambda **kwargs: connection)

    with app.test_client() as client:
        response = client.get("/budget?budget=300")

    assert response.status_code == 200
    assert b"Cork" in response.data
    assert cursor.execute.call_args.args[1] == (300,)


def test_view_destinations_page(monkeypatch):
    connection = MagicMock()
    cursor = connection.__enter__.return_value.cursor.return_value.__enter__.return_value
    cursor.fetchall.return_value = [("Cork", "Ireland", 250, "Sightseeing")]
    monkeypatch.setattr("app.routes.psycopg.connect", lambda **kwargs: connection)

    with app.test_client() as client:
        response = client.get("/destinations")

    assert response.status_code == 200
    assert b"Cork" in response.data

def test_preference_rejects_reversed_dates(monkeypatch):
    monkeypatch.setitem(app.config, "SECRET_KEY", "test-only-key")
    monkeypatch.setitem(app.config, "WTF_CSRF_ENABLED", False)

    with app.test_client() as client:
        page = client.get("/preference")
        response = client.post("/preference", data={
            "budget": "300",
            "start_date": "2027-06-10",
            "end_date": "2027-06-09",
        })

    assert page.status_code == 200
    assert b"<h1>Save Trip Preference</h1>" in page.data
    assert response.status_code == 200
    assert b"End date must be on or after the start date." in response.data

def test_recommendations_use_saved_budget(monkeypatch):
    connection = MagicMock()
    open_connection = connection.__enter__.return_value
    cursor = open_connection.cursor.return_value.__enter__.return_value

    cursor.fetchone.return_value = (4, 300)
    cursor.fetchall.return_value = [("Cork", "Ireland", 250)]
    monkeypatch.setattr("app.routes.psycopg.connect", lambda **kwargs: connection)

    with app.test_client() as client:
        response = client.get("/recommendations")

    assert response.status_code == 200
    assert b"Recommended Destinations" in response.data
    assert b"Cork" in response.data
    assert cursor.execute.call_args.args[1] == (300,)

def test_preference_saves_valid_trip(monkeypatch):
    monkeypatch.setitem(app.config, "SECRET_KEY", "test-only-key")
    monkeypatch.setitem(app.config, "WTF_CSRF_ENABLED", False)

    connection = MagicMock()
    open_connection = connection.__enter__.return_value
    cursor = open_connection.cursor.return_value.__enter__.return_value
    cursor.fetchone.return_value = (1,)
    monkeypatch.setattr("app.routes.psycopg.connect", lambda **kwargs: connection)

    with app.test_client() as client:
        response = client.post("/preference", data={
            "budget": "300",
            "start_date": "2027-06-10",
            "end_date": "2027-06-15",
        })

    assert response.status_code == 200
    assert b"Trip preference saved" in response.data

    sql, values = cursor.execute.call_args.args
    assert "INSERT INTO trip_preference" in sql
    assert values == (1, Decimal("300"), date(2027, 6, 10), date(2027, 6, 15), 6)

    
    

