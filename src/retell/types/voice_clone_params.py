# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from .._types import FileTypes, SequenceNotStr

__all__ = ["VoiceCloneParams"]


class VoiceCloneParams(TypedDict, total=False):
    files: Required[SequenceNotStr[FileTypes]]
    """Audio files to use for voice cloning.

    Up to 25 files allowed. For Cartesia, MiniMax, OpenAI and xAI, only 1 file is
    supported. For Inworld, up to 3 files are supported.
    """

    voice_name: Required[str]
    """Name for the cloned voice"""

    voice_provider: Required[
        Literal["elevenlabs", "cartesia", "minimax", "fish_audio", "platform", "inworld", "openai", "xai"]
    ]
    """Voice provider to use for cloning.

    `openai` and `xai` are available to Enterprise customers; other customers can
    contact support to enable them. An `openai` clone works only with GPT Live
    models, and an `xai` clone only with Grok speech-to-speech models.
    """

    accent: Literal[
        "American",
        "British",
        "Mexican",
        "Indian",
        "German",
        "Spanish",
        "Australian",
        "Chinese",
        "French",
        "Brazilian",
        "Japanese",
        "Filipino",
        "Irish",
        "Argentine",
        "Italian",
        "Portuguese",
        "Dutch",
        "Indonesian",
        "Singaporean",
    ]
    """Accent of voice."""

    age: Literal["Young", "Middle Aged", "Old"]
    """Age of voice."""

    consent_recording: FileTypes
    """Required for OpenAI.

    A recording of the same speaker reading, word for word, "I am the owner of this
    voice and I consent to OpenAI using this voice to create a synthetic voice
    model."
    """

    gender: Literal["male", "female", "neutral"]
    """Gender of voice."""
