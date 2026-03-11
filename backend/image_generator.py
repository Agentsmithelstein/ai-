from __future__ import annotations

"""Backward-compatible imports for image/media services."""

try:
    from .services.image_service import ALLOWED_EXTENSIONS, UPLOADS_DIR, ImageGenerator, MediaService  # type: ignore
except ImportError:  # pragma: no cover
    from services.image_service import ALLOWED_EXTENSIONS, UPLOADS_DIR, ImageGenerator, MediaService  # type: ignore
