"""
Multi-LLM Engine - Optimized for Llama 70B via Groq

PRIMARY: Llama 70B (FREE, Fast)
ALTERNATIVES: OpenAI GPT-4, Claude, Ollama

SWITCH PROVIDERS: Just change LLM_PROVIDER in .env
- groq (default, FREE)
- openai (PAID)
- anthropic (PAID)
- ollama (FREE, local)

Author: Alitata Team
"""

import os
import asyncio
import logging
from typing import Dict, Optional, Any
from datetime import datetime, timedelta
from functools import wraps
import hashlib
import json
from abc import ABC, abstractmethod

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def retry_with_backoff(max_retries=3, base_delay=1.0):
    """Retry decorator with exponential backoff."""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except Exception as e:
                    if attempt < max_retries - 1:
                        delay = base_delay * (2 ** attempt)
                        logger.warning(f"Retry {attempt + 1} in {delay}s: {e}")
                        await asyncio.sleep(delay)
                    else:
                        raise
            return None
        return wrapper
    return decorator


class ResponseCache:
    """Simple response cache."""
    
    def __init__(self, ttl_seconds=3600):
        self.cache = {}
        self.ttl = timedelta(seconds=ttl_seconds)
    
    def _make_key(self, message, model, **kwargs):
        data = f"{message}:{model}:{json.dumps(kwargs, sort_keys=True)}"
        return hashlib.sha256(data.encode()).hexdigest()
    
    def get(self, message, model, **kwargs):
        key = self._make_key(message, model, **kwargs)
        if key in self.cache:
            entry = self.cache[key]
            if datetime.now() - entry['time'] < self.ttl:
                logger.debug("Cache hit")
                return entry['response']
            del self.cache[key]
        return None
    
    def set(self, message, model, response, **kwargs):
        key = self._make_key(message, model, **kwargs)
        self.cache[key] = {'response': response, 'time': datetime.now()}


class LLMProvider(ABC):
    """Base LLM provider interface."""
    
    @abstractmethod
    async def chat(self, message, model, temperature, max_tokens):
        pass
    
    @abstractmethod
    def get_models(self):
        pass


class GroqProvider(LLMProvider):
    """
    Groq provider for Llama 70B.
    
    WHY GROQ:
    - FREE (no credit card)
    - Very fast (faster than OpenAI)
    - Llama 70B (excellent quality)
    - Generous limits
    
    GET KEY: https://console.groq.com
    """
    
    def __init__(self, api_key):
        self.api_key = api_key
        logger.info("Groq provider initialized")
    
    async def chat(self, message, model="llama-3.1-70b-versatile", 
                   temperature=0.7, max_tokens=500):
        try:
            from groq import AsyncGroq
        except ImportError:
            return "Install groq: pip install groq"
        
        client = AsyncGroq(api_key=self.api_key)
        response = await client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": message}],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content.strip()
    
    def get_models(self):
        return [
            "llama-3.1-70b-versatile",  # Primary
            "llama-3.1-8b-instant",     # Faster
            "mixtral-8x7b-32768"        # Alternative
        ]


class OpenAIProvider(LLMProvider):
    """OpenAI provider (PAID)."""
    
    def __init__(self, api_key):
        self.api_key = api_key
        logger.info("OpenAI provider initialized")
    
    async def chat(self, message, model="gpt-3.5-turbo", 
                   temperature=0.7, max_tokens=500):
        try:
            import openai
        except ImportError:
            return "Install openai: pip install openai"
        
        openai.api_key = self.api_key
        response = await openai.ChatCompletion.acreate(
            model=model,
            messages=[{"role": "user", "content": message}],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content.strip()
    
    def get_models(self):
        return ["gpt-4", "gpt-3.5-turbo", "gpt-4-turbo"]


class AnthropicProvider(LLMProvider):
    """Anthropic Claude provider (PAID)."""
    
    def __init__(self, api_key):
        self.api_key = api_key
        logger.info("Anthropic provider initialized")
    
    async def chat(self, message, model="claude-3-sonnet-20240229",
                   temperature=0.7, max_tokens=500):
        try:
            import anthropic
        except ImportError:
            return "Install anthropic: pip install anthropic"
        
        client = anthropic.AsyncAnthropic(api_key=self.api_key)
        response = await client.messages.create(
            model=model,
            messages=[{"role": "user", "content": message}],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.content[0].text
    
    def get_models(self):
        return ["claude-3-opus-20240229", "claude-3-sonnet-20240229"]


class OllamaProvider(LLMProvider):
    """Ollama provider for local models (FREE, offline)."""
    
    def __init__(self, base_url="http://localhost:11434"):
        self.base_url = base_url
        logger.info(f"Ollama provider initialized: {base_url}")
    
    async def chat(self, message, model="llama2", 
                   temperature=0.7, max_tokens=500):
        try:
            import aiohttp
        except ImportError:
            return "Install aiohttp: pip install aiohttp"
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": model,
                    "prompt": message,
                    "stream": False,
                    "options": {"temperature": temperature, "num_predict": max_tokens}
                }
            ) as resp:
                data = await resp.json()
                return data.get('response', '').strip()
    
    def get_models(self):
        return ["llama2", "llama3", "mistral", "codellama"]


class LLMEngine:
    """
    Multi-LLM Engine with automatic provider selection.
    
    DEFAULT: Groq (Llama 70B) - FREE
    
    SWITCH PROVIDERS:
    Edit .env file:
    - LLM_PROVIDER=groq (default)
    - LLM_PROVIDER=openai
    - LLM_PROVIDER=anthropic
    - LLM_PROVIDER=ollama
    
    USAGE:
    ------
    llm = LLMEngine()
    response = await llm.chat("What is 2+2?", "user_123")
    """
    
    def __init__(self, provider=None, enable_cache=True):
        self.cache = ResponseCache() if enable_cache else None
        self.stats = {'requests': 0, 'cache_hits': 0}
        
        # Get provider from env or use groq as default
        provider = provider or os.getenv('LLM_PROVIDER', 'groq')
        self.switch_provider(provider)
    
    def switch_provider(self, provider):
        """Switch to different LLM provider."""
        provider = provider.lower()
        self.current_provider = provider
        
        if provider == "groq":
            api_key = os.getenv('GROQ_API_KEY', '')
            if not api_key:
                logger.warning("⚠️ GROQ_API_KEY not set! Get free key: https://console.groq.com")
            self.provider = GroqProvider(api_key)
        
        elif provider == "openai":
            api_key = os.getenv('OPENAI_API_KEY', '')
            if not api_key:
                logger.warning("⚠️ OPENAI_API_KEY not set!")
            self.provider = OpenAIProvider(api_key)
        
        elif provider == "anthropic":
            api_key = os.getenv('ANTHROPIC_API_KEY', '')
            if not api_key:
                logger.warning("⚠️ ANTHROPIC_API_KEY not set!")
            self.provider = AnthropicProvider(api_key)
        
        elif provider == "ollama":
            base_url = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
            self.provider = OllamaProvider(base_url)
        
        else:
            raise ValueError(f"Unknown provider: {provider}. Use: groq, openai, anthropic, ollama")
        
        logger.info(f"🤖 Using LLM provider: {provider}")
    
    @retry_with_backoff(max_retries=3)
    async def chat(self, message, user_id, model=None, temperature=0.7, 
                   max_tokens=500, use_cache=True):
        """
        Send message to LLM and get response.
        
        Parameters:
        -----------
        message : str
            User's message
        user_id : str
            User ID for tracking
        model : str, optional
            Specific model (uses provider default if None)
        temperature : float
            Creativity (0-1)
        max_tokens : int
            Max response length
        use_cache : bool
            Use cached response if available
        
        Returns:
        --------
        str : LLM response
        """
        
        if not message.strip():
            raise ValueError("Message cannot be empty")
        
        # Use default model if not specified
        if model is None:
            model = self.provider.get_models()[0]
        
        # Check cache
        if use_cache and self.cache:
            cached = self.cache.get(message, model, temp=temperature, 
                                   provider=self.current_provider)
            if cached:
                self.stats['cache_hits'] += 1
                logger.info(f"📦 Cache hit for {user_id}")
                return cached
        
        logger.info(f"📨 LLM request: {user_id} → {self.current_provider} ({model})")
        
        try:
            response = await self.provider.chat(message, model, temperature, max_tokens)
            
            # Cache response
            if use_cache and self.cache:
                self.cache.set(message, model, response, temp=temperature,
                             provider=self.current_provider)
            
            self.stats['requests'] += 1
            logger.info(f"✅ Response delivered to {user_id}")
            
            return response
        
        except Exception as e:
            logger.error(f"❌ LLM error: {e}")
            return f"Error: Unable to connect to {self.current_provider}. Please try again."
    
    def get_stats(self):
        """Get usage statistics."""
        return {
            'provider': self.current_provider,
            'requests': self.stats['requests'],
            'cache_hits': self.stats['cache_hits'],
            'available_models': self.provider.get_models()
        }
    
    def get_providers(self):
        """Get list of available providers."""
        return ["groq", "openai", "anthropic", "ollama"]


# Test
if __name__ == '__main__':
    async def test():
        print("Testing LLM Engine...")
        llm = LLMEngine()
        response = await llm.chat("What is 2+2? One sentence.", "test")
        print(f"Response: {response}")
        print(f"Stats: {llm.get_stats()}")
    
    asyncio.run(test())
