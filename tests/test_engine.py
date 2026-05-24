"""
Tests for MIMO Language Tutor
"""
import pytest
import asyncio
from unittest.mock import patch, MagicMock
from src.core.engine import LanguageTutorEngine


@pytest.fixture
def engine():
    return LanguageTutorEngine(api_key="test-key")


def test_engine_init(engine):
    """Engine initializes correctly."""
    assert engine.api_key == "test-key"
    assert engine.history == []


def test_engine_init_default():
    """Engine uses env var when no key provided."""
    with patch.dict("os.environ", {"MIMO_API_KEY": "env-key"}):
        e = LanguageTutorEngine()
        assert e.api_key == "env-key"


@pytest.mark.asyncio
async def test_process_empty_input(engine):
    """Empty input returns error."""
    result = await engine.process({"input": ""})
    assert result["status"] == "error"


@pytest.mark.asyncio
@patch.object(LanguageTutorEngine, "_call_mimo")
async def test_process_valid_input(mock_call, engine):
    """Valid input produces success response."""
    mock_call.return_value = "Test response from MiMo"
    result = await engine.process({"input": "test input"})
    assert result["status"] == "success"
    assert result["answer"] == "Test response from MiMo"
    assert result["model"] == "MiMo-V2.5"
    assert len(engine.history) == 1


def test_get_history(engine):
    """History tracking works."""
    engine.history.append({"test": True})
    assert len(engine.get_history()) == 1
