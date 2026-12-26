
import requests
import sqlite3
import uuid

from config.config import BASE_URL, DATABASE_PATH


def test_get_services_returns_service_list():
    response = requests.get(f"{BASE_URL}/services")

    assert response.status_code == 200

    response_data = response.json()

    assert "services" in response_data
    assert isinstance(response_data["services"], list)

    expected_services = [
        "flooring",
        "painting",
        "tiling",
        "drywall",
        "electrical",
        "plumbing",
    ]

    assert sorted(response_data["services"]) == sorted(expected_services)


def test_create_service(admin_session):
    session = admin_session

    service_name = f"wallpaper_{uuid.uuid4().hex[:8]}"

    new_service = {
        "project_type": service_name,
        "rate": 125.0,
    }

    try:
        # Create the service using the authenticated session
        response = session.post(
            f"{BASE_URL}/services",
            json=new_service,
        )

        assert response.status_code == 200

        assert response.json() == {
            "message": f"Service '{service_name}' added successfully."
        }

        # Retrieve services using the same session
        get_response = session.get(f"{BASE_URL}/services")

        assert get_response.status_code == 200
        assert service_name in get_response.json()["services"]

        # Verify the stored rate directly in SQLite
        connection = sqlite3.connect(DATABASE_PATH)

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT rate FROM services WHERE name = ?",
                (service_name,)
            )

            result = cursor.fetchone()

            assert result is not None
            assert result[0] == 125.0

        finally:
            connection.close()

    finally:
        # Always remove the test service, even if an assertion fails
        connection = sqlite3.connect(DATABASE_PATH)

        try:
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM services WHERE name = ?",
                (service_name,)
            )
            connection.commit()

        finally:
            connection.close()


def test_delete_service(admin_session):
    session = admin_session

    service_name = f"qa_delete_{uuid.uuid4().hex[:8]}"

    new_service = {
        "project_type": service_name,
        "rate": 99.0,
    }

    try:
        # Create a temporary service
        create_response = session.post(
            f"{BASE_URL}/services",
            json=new_service,
        )

        assert create_response.status_code == 200

        # Delete the temporary service
        delete_response = session.delete(
            f"{BASE_URL}/services/{service_name}"
        )

        assert delete_response.status_code == 200

        # Verify that the service no longer exists
        get_response = session.get(f"{BASE_URL}/services")

        assert get_response.status_code == 200
        assert service_name not in get_response.json()["services"]

    finally:
        # Ensure the temporary service is removed,
        # even if an earlier assertion fails
        cleanup_response = session.delete(
            f"{BASE_URL}/services/{service_name}"
        )

        assert cleanup_response.status_code == 200
