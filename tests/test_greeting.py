from app.greeting import greeting


def test_greeting_not_empty():
    assert greeting("OSS") != ""


def test_greeting_contains_name():
    assert "OSS" in greeting("OSS")
