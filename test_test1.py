from DrumKit.webapp import app


def test_homepage_renders_drum_kit():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b'id="title"' in response.data
    assert b"Drum" in response.data
