"""Tests for LLM Engine"""

import pytest
from core.llm_engine import LLMEngine, ResponseCache


def test_cache():
    """Test response caching."""
    cache = ResponseCache()
    
    # Cache miss
    result = cache.get("test", "llama-3.1-70b-versatile")
    assert result is None
    
    # Set cache
    cache.set("test", "llama-3.1-70b-versatile", "response")
    
    # Cache hit
    result = cache.get("test", "llama-3.1-70b-versatile")
    assert result == "response"


def test_provider_switching():
    """Test switching between providers."""
    llm = LLMEngine(provider="groq")
    assert llm.current_provider == "groq"
    
    llm.switch_provider("openai")
    assert llm.current_provider == "openai"


def test_get_providers():
    """Test getting available providers."""
    llm = LLMEngine()
    providers = llm.get_providers()
    assert "groq" in providers
    assert "openai" in providers
