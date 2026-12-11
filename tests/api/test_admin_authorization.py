import pytest
import requests

from config.config import BASE_URL


@pytest.mark.parametrize(
    "method, endpoint, request_kwargs",
    [
        (
            "POST",
            "/services",
            {"json": {"name": "Unauthorized Test Service", "price": 100}},
        ),
        (
            "DELETE",
            "/services/electrical",
            {},
        ),
    ],
)
def test_unauthenticated_user_cannot_modify_services(
    method, endpoint, request_kwargs
):
    response = requests.request(
        method,
        f"{BASE_URL}{endpoint}",
        **request_kwargs
    )

    assert response.status_code == 401