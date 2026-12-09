from fastapi.testclient import TestClient


def test_health_check(client: TestClient) -> None:
    response = client.get("/health_check")
    assert response.status_code == 200
    assert response.text == ""
    assert response.content == b""
