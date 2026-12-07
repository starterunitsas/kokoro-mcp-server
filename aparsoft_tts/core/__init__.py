# aparsoft_tts/core/__init__.py

"""Core engines for Aparsoft TTS and FLUX image generation."""

from aparsoft_tts.core.engine import TTSEngine

try:  # engine_flux is not shipped in the upstream repository
    from aparsoft_tts.core.engine_flux import FluxEngine, FluxConfig
except ImportError:
    FluxEngine = FluxConfig = None

__all__ = ["TTSEngine", "FluxEngine", "FluxConfig"]
