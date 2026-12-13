from app.greeting import greeting


def test_greeting_not_empty():
    assert greeting("OSS") != ""
