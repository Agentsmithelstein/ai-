from __future__ import annotations

"""Backward-compatible imports for TTS services."""

try:
    from .services.tts_service import DEFAULT_VOICE, LANG_TO_VOICE, VOICE_PRESETS, VoiceGenerator, VoiceService  # type: ignore
except ImportError:  # pragma: no cover
    from services.tts_service import DEFAULT_VOICE, LANG_TO_VOICE, VOICE_PRESETS, VoiceGenerator, VoiceService  # type: ignore
