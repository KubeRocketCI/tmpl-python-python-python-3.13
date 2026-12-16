"""Tests of the HTTP endpoint through the Flask test client, so no running server is needed."""
import server


def test_root_call():
    """The endpoint answers with HTTP 200."""
    response = server.app.test_client().get("/api/hello")
    assert response.status_code == 200  # nosec


def test_root_call_body():
    """The endpoint returns the greeting."""
    response = server.app.test_client().get("/api/hello")
    assert response.data == server.MESSAGE.encode("utf-8")  # nosec


def test_unknown_route():
    """An unknown path is a 404."""
    response = server.app.test_client().get("/missing")
    assert response.status_code == 404  # nosec
