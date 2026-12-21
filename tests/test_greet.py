from src.greet import farewell, greet


def test_greet() -> None:
    assert greet("partner") == "Hello, partner!"


def test_farewell() -> None:
    assert farewell("partner") == "Goodbye, partner!"
