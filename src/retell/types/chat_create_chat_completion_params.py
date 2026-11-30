# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["ChatCreateChatCompletionParams"]


class ChatCreateChatCompletionParams(TypedDict, total=False):
    chat_id: Required[str]
    """Unique id of the chat to create completion."""

    content: Required[str]
    """User message to generate agent chat completion.

    The message is stored before the agent replies. An empty string stores no
    message and only has the agent take its turn.
    """

    idempotency_key: str
    """
    Identifies this user message for 24 hours, so that a request retried with the
    same key does not store the message a second time. Without it, every request
    stores a new message.
    """
