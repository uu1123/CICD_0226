import pytest
import gui


@pytest.fixture
def valid_credentials():
    return {
        "username": "admin",
        "password": "1234"
    }


@pytest.fixture
def invalid_credentials():
    return {
        "username": "wrong",
        "password": "wrong123"
    }


@pytest.fixture
def mock_entries(monkeypatch):
    class FakeEntry:
        def __init__(self, value):
            self.value = value

        def get(self):
            return self.value

    return FakeEntry


def test_valid_credentials(valid_credentials):
    result = gui.check_credentials(
        valid_credentials["username"],
        valid_credentials["password"]
    )

    assert result is True


def test_invalid_username(invalid_credentials):
    result = gui.check_credentials(
        invalid_credentials["username"],
        "1234"
    )

    assert result is False


def test_invalid_password():
    result = gui.check_credentials(
        "admin",
        "wrong123"
    )

    assert result is False


def test_empty_username():
    result = gui.check_credentials(
        "",
        "1234"
    )

    assert result is False


def test_empty_password():
    result = gui.check_credentials(
        "admin",
        ""
    )

    assert result is False


def test_login_success(monkeypatch, mock_entries, valid_credentials):
    username = valid_credentials["username"]
    password = valid_credentials["password"]

    monkeypatch.setattr(
        gui,
        "entry_user",
        mock_entries(username),
        raising=False
    )

    monkeypatch.setattr(
        gui,
        "entry_pass",
        mock_entries(password),
        raising=False
    )

    success_message = []

    def fake_showinfo(title, message):
        success_message.append((title, message))

    monkeypatch.setattr(
        gui.messagebox,
        "showinfo",
        fake_showinfo
    )

    gui.login()

    assert success_message == [
        ("Login", "Login Successful!")
    ]

def test_login_failure(monkeypatch, mock_entries, invalid_credentials):
    username = invalid_credentials["username"]
    password = invalid_credentials["password"]

    monkeypatch.setattr(
        gui,
        "entry_user",
        mock_entries(username),
        raising=False
    )

    monkeypatch.setattr(
        gui,
        "entry_pass",
        mock_entries(password),
        raising=False
    )

    error_message = []

    def fake_showerror(title, message):
        error_message.append((title, message))

    monkeypatch.setattr(
        gui.messagebox,
        "showerror",
        fake_showerror
    )

    gui.login()

    assert error_message == [
        ("Login", "Invalid Credentials")
    ]