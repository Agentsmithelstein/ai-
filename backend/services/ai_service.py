from __future__ import annotations

"""AI provider integrations for text generation."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class AIService:
    """Thin Ollama client with runtime-safe error handling."""

    def __init__(self, ollama_url: str, model: str) -> None:
        self.ollama_url = ollama_url.rstrip("/")
        self.model = model

    def generate(self, prompt: str, timeout: int = 180) -> str:
        payload = json.dumps({"model": self.model, "prompt": prompt, "stream": False}).encode("utf-8")
        request = Request(
            f"{self.ollama_url}/api/generate",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=timeout) as response:
                body = json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise RuntimeError("Failed to query Ollama") from exc
        return str(body.get("response", "")).strip()
