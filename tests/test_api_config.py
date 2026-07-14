"""Tests for api.config.validate_required_env.

The app runs entirely on the local Excel database, so nothing is
required by default (``REQUIRED_ENV_VARS = []``). The validation
helper is still exercised here with a monkeypatched requirement list
so the startup check keeps working if a deployment ever adds one.
"""

import pytest

import api.config as config
from api.config import validate_required_env


class TestValidateRequiredEnv:
    def test_nothing_required_by_default(self, monkeypatch):
        """Local Excel DB needs no env vars — a bare environment passes."""
        assert config.REQUIRED_ENV_VARS == []
        monkeypatch.delenv("API_SECRET_KEY", raising=False)
        validate_required_env()  # no raise

    def test_passes_when_all_set(self, monkeypatch):
        monkeypatch.setattr(config, "REQUIRED_ENV_VARS", ["MY_REQ_A", "MY_REQ_B"])
        monkeypatch.setenv("MY_REQ_A", "x")
        monkeypatch.setenv("MY_REQ_B", "x")
        validate_required_env()  # no raise

    def test_raises_listing_every_missing_var(self, monkeypatch):
        monkeypatch.setattr(config, "REQUIRED_ENV_VARS", ["MY_REQ_A", "MY_REQ_B"])
        monkeypatch.delenv("MY_REQ_A", raising=False)
        monkeypatch.delenv("MY_REQ_B", raising=False)
        with pytest.raises(RuntimeError) as exc:
            validate_required_env()
        msg = str(exc.value)
        assert "MY_REQ_A" in msg
        assert "MY_REQ_B" in msg

    def test_empty_string_counts_as_missing(self, monkeypatch):
        monkeypatch.setattr(config, "REQUIRED_ENV_VARS", ["MY_REQ_A"])
        monkeypatch.setenv("MY_REQ_A", "")
        with pytest.raises(RuntimeError) as exc:
            validate_required_env()
        assert "MY_REQ_A" in str(exc.value)

    def test_whitespace_only_counts_as_missing(self, monkeypatch):
        monkeypatch.setattr(config, "REQUIRED_ENV_VARS", ["MY_REQ_A"])
        monkeypatch.setenv("MY_REQ_A", "   ")
        with pytest.raises(RuntimeError) as exc:
            validate_required_env()
        assert "MY_REQ_A" in str(exc.value)

    def test_error_names_only_missing_vars(self, monkeypatch):
        monkeypatch.setattr(config, "REQUIRED_ENV_VARS", ["MY_REQ_A", "MY_REQ_B"])
        monkeypatch.setenv("MY_REQ_A", "x")
        monkeypatch.delenv("MY_REQ_B", raising=False)
        with pytest.raises(RuntimeError) as exc:
            validate_required_env()
        msg = str(exc.value)
        assert "MY_REQ_B" in msg
        assert "MY_REQ_A" not in msg
