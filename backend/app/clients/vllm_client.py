# backend/app/clients/llm_client.py
import os
import requests
from typing import List, Dict, Any, Optional
from ..config import settings

# Minimal OpenAI style wrapper and vLLM OpenAI-compatible wrapper

def openai_chat(messages: List[Dict[str, str]], model: str, max_tokens: int = 512, temperature: float = 0.2) -> Dict[str, Any]:
    import openai
    if not settings.OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY not set")
    openai.api_key = settings.OPENAI_API_KEY
    resp = openai.ChatCompletion.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return resp

def vllm_chat(messages: List[Dict[str, str]], model: str, max_tokens: int = 512, temperature: float = 0.2) -> Dict[str, Any]:
    """
    Call an OpenAI-compatible vLLM server (vllm.entrypoints.openai.api_server)
    See vLLM docs for running server. :contentReference[oaicite:1]{index=1}
    """
    base = settings.VLLM_BASE_URL
    if not base:
        raise RuntimeError("VLLM_BASE_URL not configured")
    payload = {"model": model, "messages": messages, "max_tokens": max_tokens, "temperature": temperature}
    r = requests.post(f"{base}/chat/completions", json=payload, timeout=60)
    r.raise_for_status()
    return r.json()

def chat(messages: List[Dict[str, str]], model: str, **kwargs) -> Dict[str, Any]:
    provider = settings.LLM_PROVIDER.lower()
    if provider == "vllm":
        return vllm_chat(messages, model=model, **kwargs)
    return openai_chat(messages, model=model, **kwargs)
