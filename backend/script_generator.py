from __future__ import annotations

"""Backward-compatible imports for script services."""

try:
    from .services.script_service import (  # type: ignore
        STYLE_PROMPTS,
        ScenePlan,
        ScriptGenerator,
        ScriptPackage,
        ScriptService,
        validate_script_structure,
    )
except ImportError:  # pragma: no cover
    from services.script_service import (  # type: ignore
        STYLE_PROMPTS,
        ScenePlan,
        ScriptGenerator,
        ScriptPackage,
        ScriptService,
        validate_script_structure,
    )
