import pytest


@pytest.mark.api
@pytest.mark.negative
def test_get_nonexistent_booking(booking_client):
    assert booking_client.get_booking(99999999).status_code == 404


@pytest.mark.api
@pytest.mark.negative
def test_auth_with_wrong_credentials(booking_client):
    resp = booking_client.get_token("admin", "wrong_password")
    assert resp.status_code == 200  # Restful-Booker quirk: returns 200 with a reason
    assert "token" not in resp.json()
    assert resp.json()["reason"] == "Bad credentials"


@pytest.mark.api
@pytest.mark.negative
def test_delete_without_valid_token(booking_client, created_booking):
    resp = booking_client.delete_booking(created_booking, "invalid_token")
    assert resp.status_code == 403


@pytest.mark.api
@pytest.mark.negative
def test_update_without_valid_token(booking_client, created_booking, booking_payload):
    resp = booking_client.update_booking(created_booking, booking_payload, "invalid_token")
    assert resp.status_code == 403


@pytest.mark.api
@pytest.mark.negative
def test_create_booking_with_missing_fields(booking_client):
    resp = booking_client.create_booking({"firstname": "OnlyName"})
    assert resp.status_code in (400, 500)
