import pytest
import app.main as main


def test_startup_requires_secret_key(monkeypatch):
    monkeypatch.setattr(main, "SECRET_KEY", "")
    with pytest.raises(RuntimeError, match="SECRET_KEY environment variable is required"):
        main.startup()
