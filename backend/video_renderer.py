from __future__ import annotations

"""Backward-compatible imports for video rendering services."""

try:
    from .services.video_service import RenderService, VideoRenderer  # type: ignore
except ImportError:  # pragma: no cover
    from services.video_service import RenderService, VideoRenderer  # type: ignore
