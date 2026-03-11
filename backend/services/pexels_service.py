from __future__ import annotations

"""Pexels API helpers with retry + empty-response handling."""

import time
from pathlib import Path

import requests


class PexelsService:
    def __init__(self, api_key: str, *, retries: int = 3, backoff_seconds: float = 0.7) -> None:
        self.api_key = api_key
        self.retries = max(1, retries)
        self.backoff_seconds = max(0.1, backoff_seconds)

    def _get(self, url: str, *, params: dict[str, object], timeout: int) -> dict[str, object]:
        last_error: Exception | None = None
        for attempt in range(self.retries):
            try:
                response = requests.get(
                    url,
                    headers={"Authorization": self.api_key},
                    params=params,
                    timeout=timeout,
                )
                response.raise_for_status()
                payload = response.json()
                if isinstance(payload, dict):
                    return payload
                return {}
            except Exception as exc:
                last_error = exc
                if attempt < self.retries - 1:
                    time.sleep(self.backoff_seconds * (attempt + 1))
        if last_error:
            raise RuntimeError("Pexels request failed") from last_error
        return {}

    def search_photos(self, query: str, per_page: int = 15) -> list[dict[str, object]]:
        payload = self._get(
            "https://api.pexels.com/v1/search",
            params={"query": query, "per_page": per_page, "orientation": "landscape"},
            timeout=15,
        )
        photos = payload.get("photos", [])
        return list(photos) if isinstance(photos, list) else []

    def search_videos(self, query: str, per_page: int = 5) -> list[dict[str, object]]:
        payload = self._get(
            "https://api.pexels.com/videos/search",
            params={"query": query, "per_page": per_page, "orientation": "landscape", "size": "medium"},
            timeout=20,
        )
        videos = payload.get("videos", [])
        return list(videos) if isinstance(videos, list) else []

    def download_asset(self, url: str, output_path: Path, *, timeout: int = 60) -> bool:
        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with requests.get(url, stream=True, timeout=timeout) as response:
                response.raise_for_status()
                with output_path.open("wb") as handle:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            handle.write(chunk)
            return output_path.exists() and output_path.stat().st_size > 0
        except Exception:
            return False
