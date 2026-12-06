import pytest
from jsonschema import validate

BOOKING_SCHEMA = {
    "type": "object",
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "number"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
        },
    },
}


@pytest.mark.api
@pytest.mark.smoke
def test_create_booking(booking_client, booking_payload):
    resp = booking_client.create_booking(booking_payload)
    assert resp.status_code == 200
    body = resp.json()
    assert body["bookingid"] > 0
    assert body["booking"]["firstname"] == booking_payload["firstname"]
    validate(instance=body["booking"], schema=BOOKING_SCHEMA)


@pytest.mark.api
@pytest.mark.smoke
def test_get_booking(booking_client, created_booking, booking_payload):
    resp = booking_client.get_booking(created_booking)
    assert resp.status_code == 200
    assert resp.json()["lastname"] == booking_payload["lastname"]
    validate(instance=resp.json(), schema=BOOKING_SCHEMA)


@pytest.mark.api
@pytest.mark.regression
def test_get_all_booking_ids(booking_client):
    resp = booking_client.get_booking_ids()
    assert resp.status_code == 200
    assert isinstance(resp.json(), list) and len(resp.json()) > 0


@pytest.mark.api
@pytest.mark.regression
def test_update_booking(booking_client, created_booking, booking_payload, auth_token):
    booking_payload["firstname"] = "Updated"
    booking_payload["totalprice"] = 999
    resp = booking_client.update_booking(created_booking, booking_payload, auth_token)
    assert resp.status_code == 200
    assert resp.json()["firstname"] == "Updated"
    assert resp.json()["totalprice"] == 999


@pytest.mark.api
@pytest.mark.regression
def test_partial_update_booking(booking_client, created_booking, auth_token):
    resp = booking_client.partial_update_booking(created_booking, {"firstname": "Patched"}, auth_token)
    assert resp.status_code == 200
    assert resp.json()["firstname"] == "Patched"


@pytest.mark.api
@pytest.mark.regression
def test_delete_booking(booking_client, booking_payload, auth_token):
    booking_id = booking_client.create_booking(booking_payload).json()["bookingid"]
    resp = booking_client.delete_booking(booking_id, auth_token)
    assert resp.status_code == 201
    assert booking_client.get_booking(booking_id).status_code == 404


@pytest.mark.api
@pytest.mark.regression
def test_response_time_under_5_seconds(booking_client):
    resp = booking_client.get_booking_ids()
    assert resp.elapsed.total_seconds() < 5
