# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from retell import Retell, AsyncRetell
from tests.utils import assert_matches_type
from retell.types import (
    ConversationFlowResponse,
    ConversationFlowListResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestConversationFlow:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                }
            ],
            start_speaker="agent",
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                    "allow_dtmf_interruption": True,
                    "always_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "boosted_keywords": ["string"],
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "display_position": {
                        "x": 0,
                        "y": 0,
                    },
                    "edges": [
                        {
                            "id": "edge_1",
                            "transition_condition": {
                                "prompt": "Customer wants to book appointment",
                                "type": "prompt",
                            },
                            "destination_node_id": "book_appointment",
                        }
                    ],
                    "else_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "excluded_as_needed_kb_ids": ["string"],
                    "excluded_kb_ids": ["string"],
                    "finetune_conversation_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                        }
                    ],
                    "finetune_transition_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                            "destination_node_id": "destination_node_id",
                        }
                    ],
                    "global_node_setting": {
                        "condition": "x",
                        "cool_down": 1,
                        "go_back_conditions": [
                            {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            }
                        ],
                        "negative_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                        "positive_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                    },
                    "interruption_sensitivity": 0,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        }
                    },
                    "name": "name",
                    "reminder_max_count": 0,
                    "reminder_trigger_ms": 1,
                    "responsiveness": 0,
                    "skip_response_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "skippable": True,
                    "stt_mode": "fast",
                    "voice_speed": 0.5,
                }
            ],
            start_speaker="agent",
            as_needed_kb_config={
                "execution_message_description": "execution_message_description",
                "execution_message_type": "prompt",
                "speak_during_execution": True,
                "when_to_search": "when_to_search",
            },
            as_needed_knowledge_base_ids=["string"],
            begin_after_user_silence_ms=2000,
            begin_tag_display_position={
                "x": 100,
                "y": 200,
            },
            components=[
                {
                    "name": "Customer Information Collector",
                    "nodes": [
                        {
                            "id": "collect_info",
                            "instruction": {
                                "text": "Ask the customer for their name and contact information.",
                                "type": "prompt",
                            },
                            "type": "conversation",
                            "allow_dtmf_interruption": True,
                            "always_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "as_needed_kb_config": {
                                "execution_message_description": "execution_message_description",
                                "execution_message_type": "prompt",
                                "speak_during_execution": True,
                                "when_to_search": "when_to_search",
                            },
                            "as_needed_knowledge_base_ids": ["string"],
                            "boosted_keywords": ["string"],
                            "custom_stt_config": {
                                "endpointing_ms": 0,
                                "provider": "azure",
                                "model": "nova-3",
                            },
                            "display_position": {
                                "x": 0,
                                "y": 0,
                            },
                            "edges": [
                                {
                                    "id": "id",
                                    "transition_condition": {
                                        "prompt": "x",
                                        "type": "prompt",
                                    },
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "else_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "excluded_as_needed_kb_ids": ["string"],
                            "excluded_kb_ids": ["string"],
                            "finetune_conversation_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                }
                            ],
                            "finetune_transition_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "global_node_setting": {
                                "condition": "x",
                                "cool_down": 1,
                                "go_back_conditions": [
                                    {
                                        "id": "id",
                                        "transition_condition": {
                                            "prompt": "x",
                                            "type": "prompt",
                                        },
                                        "destination_node_id": "destination_node_id",
                                    }
                                ],
                                "negative_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                                "positive_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                            },
                            "interruption_sensitivity": 0,
                            "kb_config": {
                                "filter_score": 0.6,
                                "top_k": 3,
                            },
                            "knowledge_base_ids": ["kb_001", "kb_002"],
                            "model_config": {
                                "primary": {
                                    "model": "gpt-4.1",
                                    "tier": "standard",
                                }
                            },
                            "name": "name",
                            "reminder_max_count": 0,
                            "reminder_trigger_ms": 1,
                            "responsiveness": 0,
                            "skip_response_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "skippable": True,
                            "stt_mode": "fast",
                            "voice_speed": 0.5,
                        }
                    ],
                    "begin_tag_display_position": {
                        "x": 100,
                        "y": 200,
                    },
                    "flex_mode": False,
                    "mcps": [
                        {
                            "name": "name",
                            "url": "url",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "query_params": {
                                "index": "1",
                                "key": "value",
                            },
                            "timeout_ms": 0,
                        }
                    ],
                    "notes": [
                        {
                            "id": "note_abc123",
                            "content": "Remember to handle edge cases here.",
                            "display_position": {
                                "x": 300,
                                "y": 150,
                            },
                            "size": {
                                "height": 100,
                                "width": 200,
                            },
                        }
                    ],
                    "start_node_id": "collect_info",
                    "tools": [
                        {
                            "name": "get_customer_info",
                            "type": "custom",
                            "url": "https://api.example.com/customer",
                            "args_at_root": True,
                            "description": "Get customer information from database",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "max_retry": 0,
                            "method": "GET",
                            "parameter_type": "json",
                            "parameters": {
                                "properties": {},
                                "type": "object",
                                "additional_properties": True,
                                "required": ["string"],
                            },
                            "query_params": {
                                "page": "1",
                                "sort": "asc",
                            },
                            "response_variables": {"user_name": "data.user.name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                            "timeout_ms": 1000,
                            "tool_id": "tool_001",
                        }
                    ],
                }
            ],
            default_dynamic_variables={
                "company_name": "Retell Inc",
                "support_hours": "9 AM - 5 PM",
            },
            flex_mode=False,
            global_prompt="You are a helpful customer service agent.",
            is_transfer_cf=False,
            kb_config={
                "filter_score": 0.6,
                "top_k": 3,
            },
            knowledge_base_ids=["kb_001", "kb_002"],
            mcps=[
                {
                    "name": "name",
                    "url": "url",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "query_params": {
                        "index": "1",
                        "key": "value",
                    },
                    "timeout_ms": 0,
                }
            ],
            model_config={
                "backup": {
                    "model": "gpt-4.1",
                    "kick_in_timeout_ms": 300,
                    "tier": "standard",
                },
                "primary": {
                    "model": "gpt-4.1",
                    "tier": "standard",
                },
                "temperature": 0,
                "type": "cascading",
            },
            notes=[
                {
                    "id": "note_abc123",
                    "content": "Remember to handle edge cases here.",
                    "display_position": {
                        "x": 300,
                        "y": 150,
                    },
                    "size": {
                        "height": 100,
                        "width": 200,
                    },
                }
            ],
            start_node_id="start",
            tools=[
                {
                    "name": "get_customer_info",
                    "type": "custom",
                    "url": "https://api.example.com/customer",
                    "args_at_root": True,
                    "description": "Get customer information from database",
                    "enable_typing_sound": True,
                    "execution_message_description": "execution_message_description",
                    "execution_message_type": "prompt",
                    "execution_status_variable": "execution_status_variable",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "max_retry": 0,
                    "method": "GET",
                    "parameter_type": "json",
                    "parameters": {
                        "properties": {},
                        "type": "object",
                        "additional_properties": True,
                        "required": ["string"],
                    },
                    "query_params": {
                        "page": "1",
                        "sort": "asc",
                    },
                    "response_variables": {"user_name": "data.user.name"},
                    "speak_after_execution": True,
                    "speak_before_execution": True,
                    "speak_during_execution": True,
                    "timeout_ms": 1000,
                    "tool_id": "tool_001",
                }
            ],
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Retell) -> None:
        response = client.conversation_flow.with_raw_response.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                }
            ],
            start_speaker="agent",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = response.parse()
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Retell) -> None:
        with client.conversation_flow.with_streaming_response.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                }
            ],
            start_speaker="agent",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = response.parse()
            assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.retrieve(
            conversation_flow_id="conversation_flow_id",
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.retrieve(
            conversation_flow_id="conversation_flow_id",
            version=1,
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Retell) -> None:
        response = client.conversation_flow.with_raw_response.retrieve(
            conversation_flow_id="conversation_flow_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = response.parse()
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Retell) -> None:
        with client.conversation_flow.with_streaming_response.retrieve(
            conversation_flow_id="conversation_flow_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = response.parse()
            assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_flow_id` but received ''"):
            client.conversation_flow.with_raw_response.retrieve(
                conversation_flow_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.update(
            conversation_flow_id="conversation_flow_id",
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.update(
            conversation_flow_id="conversation_flow_id",
            version=1,
            as_needed_kb_config={
                "execution_message_description": "execution_message_description",
                "execution_message_type": "prompt",
                "speak_during_execution": True,
                "when_to_search": "when_to_search",
            },
            as_needed_knowledge_base_ids=["string"],
            begin_after_user_silence_ms=2000,
            begin_tag_display_position={
                "x": 100,
                "y": 200,
            },
            components=[
                {
                    "name": "Customer Information Collector",
                    "nodes": [
                        {
                            "id": "collect_info",
                            "instruction": {
                                "text": "Ask the customer for their name and contact information.",
                                "type": "prompt",
                            },
                            "type": "conversation",
                            "allow_dtmf_interruption": True,
                            "always_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "as_needed_kb_config": {
                                "execution_message_description": "execution_message_description",
                                "execution_message_type": "prompt",
                                "speak_during_execution": True,
                                "when_to_search": "when_to_search",
                            },
                            "as_needed_knowledge_base_ids": ["string"],
                            "boosted_keywords": ["string"],
                            "custom_stt_config": {
                                "endpointing_ms": 0,
                                "provider": "azure",
                                "model": "nova-3",
                            },
                            "display_position": {
                                "x": 0,
                                "y": 0,
                            },
                            "edges": [
                                {
                                    "id": "id",
                                    "transition_condition": {
                                        "prompt": "x",
                                        "type": "prompt",
                                    },
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "else_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "excluded_as_needed_kb_ids": ["string"],
                            "excluded_kb_ids": ["string"],
                            "finetune_conversation_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                }
                            ],
                            "finetune_transition_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "global_node_setting": {
                                "condition": "x",
                                "cool_down": 1,
                                "go_back_conditions": [
                                    {
                                        "id": "id",
                                        "transition_condition": {
                                            "prompt": "x",
                                            "type": "prompt",
                                        },
                                        "destination_node_id": "destination_node_id",
                                    }
                                ],
                                "negative_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                                "positive_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                            },
                            "interruption_sensitivity": 0,
                            "kb_config": {
                                "filter_score": 0.6,
                                "top_k": 3,
                            },
                            "knowledge_base_ids": ["kb_001", "kb_002"],
                            "model_config": {
                                "primary": {
                                    "model": "gpt-4.1",
                                    "tier": "standard",
                                }
                            },
                            "name": "name",
                            "reminder_max_count": 0,
                            "reminder_trigger_ms": 1,
                            "responsiveness": 0,
                            "skip_response_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "skippable": True,
                            "stt_mode": "fast",
                            "voice_speed": 0.5,
                        }
                    ],
                    "begin_tag_display_position": {
                        "x": 100,
                        "y": 200,
                    },
                    "flex_mode": False,
                    "mcps": [
                        {
                            "name": "name",
                            "url": "url",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "query_params": {
                                "index": "1",
                                "key": "value",
                            },
                            "timeout_ms": 0,
                        }
                    ],
                    "notes": [
                        {
                            "id": "note_abc123",
                            "content": "Remember to handle edge cases here.",
                            "display_position": {
                                "x": 300,
                                "y": 150,
                            },
                            "size": {
                                "height": 100,
                                "width": 200,
                            },
                        }
                    ],
                    "start_node_id": "collect_info",
                    "tools": [
                        {
                            "name": "get_customer_info",
                            "type": "custom",
                            "url": "https://api.example.com/customer",
                            "args_at_root": True,
                            "description": "Get customer information from database",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "max_retry": 0,
                            "method": "GET",
                            "parameter_type": "json",
                            "parameters": {
                                "properties": {},
                                "type": "object",
                                "additional_properties": True,
                                "required": ["string"],
                            },
                            "query_params": {
                                "page": "1",
                                "sort": "asc",
                            },
                            "response_variables": {"user_name": "data.user.name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                            "timeout_ms": 1000,
                            "tool_id": "tool_001",
                        }
                    ],
                }
            ],
            default_dynamic_variables={
                "company_name": "Retell Inc",
                "support_hours": "9 AM - 5 PM",
            },
            flex_mode=False,
            global_prompt="You are a helpful customer service agent.",
            is_transfer_cf=False,
            kb_config={
                "filter_score": 0.6,
                "top_k": 3,
            },
            knowledge_base_ids=["kb_001", "kb_002"],
            mcps=[
                {
                    "name": "name",
                    "url": "url",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "query_params": {
                        "index": "1",
                        "key": "value",
                    },
                    "timeout_ms": 0,
                }
            ],
            model_config={
                "backup": {
                    "model": "gpt-4.1",
                    "kick_in_timeout_ms": 300,
                    "tier": "standard",
                },
                "primary": {
                    "model": "gpt-4.1",
                    "tier": "standard",
                },
                "temperature": 0,
                "type": "cascading",
            },
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                    "allow_dtmf_interruption": True,
                    "always_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "boosted_keywords": ["string"],
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "display_position": {
                        "x": 0,
                        "y": 0,
                    },
                    "edges": [
                        {
                            "id": "edge_1",
                            "transition_condition": {
                                "prompt": "Customer wants to book appointment",
                                "type": "prompt",
                            },
                            "destination_node_id": "book_appointment",
                        }
                    ],
                    "else_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "excluded_as_needed_kb_ids": ["string"],
                    "excluded_kb_ids": ["string"],
                    "finetune_conversation_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                        }
                    ],
                    "finetune_transition_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                            "destination_node_id": "destination_node_id",
                        }
                    ],
                    "global_node_setting": {
                        "condition": "x",
                        "cool_down": 1,
                        "go_back_conditions": [
                            {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            }
                        ],
                        "negative_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                        "positive_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                    },
                    "interruption_sensitivity": 0,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        }
                    },
                    "name": "name",
                    "reminder_max_count": 0,
                    "reminder_trigger_ms": 1,
                    "responsiveness": 0,
                    "skip_response_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "skippable": True,
                    "stt_mode": "fast",
                    "voice_speed": 0.5,
                }
            ],
            notes=[
                {
                    "id": "note_abc123",
                    "content": "Remember to handle edge cases here.",
                    "display_position": {
                        "x": 300,
                        "y": 150,
                    },
                    "size": {
                        "height": 100,
                        "width": 200,
                    },
                }
            ],
            start_node_id="start",
            start_speaker="agent",
            tools=[
                {
                    "name": "get_customer_info",
                    "type": "custom",
                    "url": "https://api.example.com/customer",
                    "args_at_root": True,
                    "description": "Get customer information from database",
                    "enable_typing_sound": True,
                    "execution_message_description": "execution_message_description",
                    "execution_message_type": "prompt",
                    "execution_status_variable": "execution_status_variable",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "max_retry": 0,
                    "method": "GET",
                    "parameter_type": "json",
                    "parameters": {
                        "properties": {},
                        "type": "object",
                        "additional_properties": True,
                        "required": ["string"],
                    },
                    "query_params": {
                        "page": "1",
                        "sort": "asc",
                    },
                    "response_variables": {"user_name": "data.user.name"},
                    "speak_after_execution": True,
                    "speak_before_execution": True,
                    "speak_during_execution": True,
                    "timeout_ms": 1000,
                    "tool_id": "tool_001",
                }
            ],
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Retell) -> None:
        response = client.conversation_flow.with_raw_response.update(
            conversation_flow_id="conversation_flow_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = response.parse()
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Retell) -> None:
        with client.conversation_flow.with_streaming_response.update(
            conversation_flow_id="conversation_flow_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = response.parse()
            assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_flow_id` but received ''"):
            client.conversation_flow.with_raw_response.update(
                conversation_flow_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.list()
        assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.list(
            limit=1000,
            pagination_key="pagination_key",
            sort_order="ascending",
        )
        assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Retell) -> None:
        response = client.conversation_flow.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = response.parse()
        assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Retell) -> None:
        with client.conversation_flow.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = response.parse()
            assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.delete(
            conversation_flow_id="conversation_flow_id",
        )
        assert conversation_flow is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: Retell) -> None:
        conversation_flow = client.conversation_flow.delete(
            conversation_flow_id="conversation_flow_id",
            force_delete=True,
        )
        assert conversation_flow is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Retell) -> None:
        response = client.conversation_flow.with_raw_response.delete(
            conversation_flow_id="conversation_flow_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = response.parse()
        assert conversation_flow is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Retell) -> None:
        with client.conversation_flow.with_streaming_response.delete(
            conversation_flow_id="conversation_flow_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = response.parse()
            assert conversation_flow is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_flow_id` but received ''"):
            client.conversation_flow.with_raw_response.delete(
                conversation_flow_id="",
            )


class TestAsyncConversationFlow:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                }
            ],
            start_speaker="agent",
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                    "allow_dtmf_interruption": True,
                    "always_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "boosted_keywords": ["string"],
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "display_position": {
                        "x": 0,
                        "y": 0,
                    },
                    "edges": [
                        {
                            "id": "edge_1",
                            "transition_condition": {
                                "prompt": "Customer wants to book appointment",
                                "type": "prompt",
                            },
                            "destination_node_id": "book_appointment",
                        }
                    ],
                    "else_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "excluded_as_needed_kb_ids": ["string"],
                    "excluded_kb_ids": ["string"],
                    "finetune_conversation_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                        }
                    ],
                    "finetune_transition_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                            "destination_node_id": "destination_node_id",
                        }
                    ],
                    "global_node_setting": {
                        "condition": "x",
                        "cool_down": 1,
                        "go_back_conditions": [
                            {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            }
                        ],
                        "negative_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                        "positive_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                    },
                    "interruption_sensitivity": 0,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        }
                    },
                    "name": "name",
                    "reminder_max_count": 0,
                    "reminder_trigger_ms": 1,
                    "responsiveness": 0,
                    "skip_response_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "skippable": True,
                    "stt_mode": "fast",
                    "voice_speed": 0.5,
                }
            ],
            start_speaker="agent",
            as_needed_kb_config={
                "execution_message_description": "execution_message_description",
                "execution_message_type": "prompt",
                "speak_during_execution": True,
                "when_to_search": "when_to_search",
            },
            as_needed_knowledge_base_ids=["string"],
            begin_after_user_silence_ms=2000,
            begin_tag_display_position={
                "x": 100,
                "y": 200,
            },
            components=[
                {
                    "name": "Customer Information Collector",
                    "nodes": [
                        {
                            "id": "collect_info",
                            "instruction": {
                                "text": "Ask the customer for their name and contact information.",
                                "type": "prompt",
                            },
                            "type": "conversation",
                            "allow_dtmf_interruption": True,
                            "always_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "as_needed_kb_config": {
                                "execution_message_description": "execution_message_description",
                                "execution_message_type": "prompt",
                                "speak_during_execution": True,
                                "when_to_search": "when_to_search",
                            },
                            "as_needed_knowledge_base_ids": ["string"],
                            "boosted_keywords": ["string"],
                            "custom_stt_config": {
                                "endpointing_ms": 0,
                                "provider": "azure",
                                "model": "nova-3",
                            },
                            "display_position": {
                                "x": 0,
                                "y": 0,
                            },
                            "edges": [
                                {
                                    "id": "id",
                                    "transition_condition": {
                                        "prompt": "x",
                                        "type": "prompt",
                                    },
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "else_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "excluded_as_needed_kb_ids": ["string"],
                            "excluded_kb_ids": ["string"],
                            "finetune_conversation_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                }
                            ],
                            "finetune_transition_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "global_node_setting": {
                                "condition": "x",
                                "cool_down": 1,
                                "go_back_conditions": [
                                    {
                                        "id": "id",
                                        "transition_condition": {
                                            "prompt": "x",
                                            "type": "prompt",
                                        },
                                        "destination_node_id": "destination_node_id",
                                    }
                                ],
                                "negative_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                                "positive_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                            },
                            "interruption_sensitivity": 0,
                            "kb_config": {
                                "filter_score": 0.6,
                                "top_k": 3,
                            },
                            "knowledge_base_ids": ["kb_001", "kb_002"],
                            "model_config": {
                                "primary": {
                                    "model": "gpt-4.1",
                                    "tier": "standard",
                                }
                            },
                            "name": "name",
                            "reminder_max_count": 0,
                            "reminder_trigger_ms": 1,
                            "responsiveness": 0,
                            "skip_response_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "skippable": True,
                            "stt_mode": "fast",
                            "voice_speed": 0.5,
                        }
                    ],
                    "begin_tag_display_position": {
                        "x": 100,
                        "y": 200,
                    },
                    "flex_mode": False,
                    "mcps": [
                        {
                            "name": "name",
                            "url": "url",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "query_params": {
                                "index": "1",
                                "key": "value",
                            },
                            "timeout_ms": 0,
                        }
                    ],
                    "notes": [
                        {
                            "id": "note_abc123",
                            "content": "Remember to handle edge cases here.",
                            "display_position": {
                                "x": 300,
                                "y": 150,
                            },
                            "size": {
                                "height": 100,
                                "width": 200,
                            },
                        }
                    ],
                    "start_node_id": "collect_info",
                    "tools": [
                        {
                            "name": "get_customer_info",
                            "type": "custom",
                            "url": "https://api.example.com/customer",
                            "args_at_root": True,
                            "description": "Get customer information from database",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "max_retry": 0,
                            "method": "GET",
                            "parameter_type": "json",
                            "parameters": {
                                "properties": {},
                                "type": "object",
                                "additional_properties": True,
                                "required": ["string"],
                            },
                            "query_params": {
                                "page": "1",
                                "sort": "asc",
                            },
                            "response_variables": {"user_name": "data.user.name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                            "timeout_ms": 1000,
                            "tool_id": "tool_001",
                        }
                    ],
                }
            ],
            default_dynamic_variables={
                "company_name": "Retell Inc",
                "support_hours": "9 AM - 5 PM",
            },
            flex_mode=False,
            global_prompt="You are a helpful customer service agent.",
            is_transfer_cf=False,
            kb_config={
                "filter_score": 0.6,
                "top_k": 3,
            },
            knowledge_base_ids=["kb_001", "kb_002"],
            mcps=[
                {
                    "name": "name",
                    "url": "url",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "query_params": {
                        "index": "1",
                        "key": "value",
                    },
                    "timeout_ms": 0,
                }
            ],
            model_config={
                "backup": {
                    "model": "gpt-4.1",
                    "kick_in_timeout_ms": 300,
                    "tier": "standard",
                },
                "primary": {
                    "model": "gpt-4.1",
                    "tier": "standard",
                },
                "temperature": 0,
                "type": "cascading",
            },
            notes=[
                {
                    "id": "note_abc123",
                    "content": "Remember to handle edge cases here.",
                    "display_position": {
                        "x": 300,
                        "y": 150,
                    },
                    "size": {
                        "height": 100,
                        "width": 200,
                    },
                }
            ],
            start_node_id="start",
            tools=[
                {
                    "name": "get_customer_info",
                    "type": "custom",
                    "url": "https://api.example.com/customer",
                    "args_at_root": True,
                    "description": "Get customer information from database",
                    "enable_typing_sound": True,
                    "execution_message_description": "execution_message_description",
                    "execution_message_type": "prompt",
                    "execution_status_variable": "execution_status_variable",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "max_retry": 0,
                    "method": "GET",
                    "parameter_type": "json",
                    "parameters": {
                        "properties": {},
                        "type": "object",
                        "additional_properties": True,
                        "required": ["string"],
                    },
                    "query_params": {
                        "page": "1",
                        "sort": "asc",
                    },
                    "response_variables": {"user_name": "data.user.name"},
                    "speak_after_execution": True,
                    "speak_before_execution": True,
                    "speak_during_execution": True,
                    "timeout_ms": 1000,
                    "tool_id": "tool_001",
                }
            ],
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRetell) -> None:
        response = await async_client.conversation_flow.with_raw_response.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                }
            ],
            start_speaker="agent",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = await response.parse()
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRetell) -> None:
        async with async_client.conversation_flow.with_streaming_response.create(
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                }
            ],
            start_speaker="agent",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = await response.parse()
            assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.retrieve(
            conversation_flow_id="conversation_flow_id",
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.retrieve(
            conversation_flow_id="conversation_flow_id",
            version=1,
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncRetell) -> None:
        response = await async_client.conversation_flow.with_raw_response.retrieve(
            conversation_flow_id="conversation_flow_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = await response.parse()
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncRetell) -> None:
        async with async_client.conversation_flow.with_streaming_response.retrieve(
            conversation_flow_id="conversation_flow_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = await response.parse()
            assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_flow_id` but received ''"):
            await async_client.conversation_flow.with_raw_response.retrieve(
                conversation_flow_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.update(
            conversation_flow_id="conversation_flow_id",
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.update(
            conversation_flow_id="conversation_flow_id",
            version=1,
            as_needed_kb_config={
                "execution_message_description": "execution_message_description",
                "execution_message_type": "prompt",
                "speak_during_execution": True,
                "when_to_search": "when_to_search",
            },
            as_needed_knowledge_base_ids=["string"],
            begin_after_user_silence_ms=2000,
            begin_tag_display_position={
                "x": 100,
                "y": 200,
            },
            components=[
                {
                    "name": "Customer Information Collector",
                    "nodes": [
                        {
                            "id": "collect_info",
                            "instruction": {
                                "text": "Ask the customer for their name and contact information.",
                                "type": "prompt",
                            },
                            "type": "conversation",
                            "allow_dtmf_interruption": True,
                            "always_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "as_needed_kb_config": {
                                "execution_message_description": "execution_message_description",
                                "execution_message_type": "prompt",
                                "speak_during_execution": True,
                                "when_to_search": "when_to_search",
                            },
                            "as_needed_knowledge_base_ids": ["string"],
                            "boosted_keywords": ["string"],
                            "custom_stt_config": {
                                "endpointing_ms": 0,
                                "provider": "azure",
                                "model": "nova-3",
                            },
                            "display_position": {
                                "x": 0,
                                "y": 0,
                            },
                            "edges": [
                                {
                                    "id": "id",
                                    "transition_condition": {
                                        "prompt": "x",
                                        "type": "prompt",
                                    },
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "else_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "excluded_as_needed_kb_ids": ["string"],
                            "excluded_kb_ids": ["string"],
                            "finetune_conversation_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                }
                            ],
                            "finetune_transition_examples": [
                                {
                                    "id": "id",
                                    "transcript": [
                                        {
                                            "content": "content",
                                            "role": "agent",
                                        }
                                    ],
                                    "destination_node_id": "destination_node_id",
                                }
                            ],
                            "global_node_setting": {
                                "condition": "x",
                                "cool_down": 1,
                                "go_back_conditions": [
                                    {
                                        "id": "id",
                                        "transition_condition": {
                                            "prompt": "x",
                                            "type": "prompt",
                                        },
                                        "destination_node_id": "destination_node_id",
                                    }
                                ],
                                "negative_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                                "positive_finetune_examples": [
                                    {
                                        "transcript": [
                                            {
                                                "content": "content",
                                                "role": "agent",
                                            }
                                        ]
                                    }
                                ],
                            },
                            "interruption_sensitivity": 0,
                            "kb_config": {
                                "filter_score": 0.6,
                                "top_k": 3,
                            },
                            "knowledge_base_ids": ["kb_001", "kb_002"],
                            "model_config": {
                                "primary": {
                                    "model": "gpt-4.1",
                                    "tier": "standard",
                                }
                            },
                            "name": "name",
                            "reminder_max_count": 0,
                            "reminder_trigger_ms": 1,
                            "responsiveness": 0,
                            "skip_response_edge": {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            },
                            "skippable": True,
                            "stt_mode": "fast",
                            "voice_speed": 0.5,
                        }
                    ],
                    "begin_tag_display_position": {
                        "x": 100,
                        "y": 200,
                    },
                    "flex_mode": False,
                    "mcps": [
                        {
                            "name": "name",
                            "url": "url",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "query_params": {
                                "index": "1",
                                "key": "value",
                            },
                            "timeout_ms": 0,
                        }
                    ],
                    "notes": [
                        {
                            "id": "note_abc123",
                            "content": "Remember to handle edge cases here.",
                            "display_position": {
                                "x": 300,
                                "y": 150,
                            },
                            "size": {
                                "height": 100,
                                "width": 200,
                            },
                        }
                    ],
                    "start_node_id": "collect_info",
                    "tools": [
                        {
                            "name": "get_customer_info",
                            "type": "custom",
                            "url": "https://api.example.com/customer",
                            "args_at_root": True,
                            "description": "Get customer information from database",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "headers": {"Authorization": "Bearer 1234567890"},
                            "max_retry": 0,
                            "method": "GET",
                            "parameter_type": "json",
                            "parameters": {
                                "properties": {},
                                "type": "object",
                                "additional_properties": True,
                                "required": ["string"],
                            },
                            "query_params": {
                                "page": "1",
                                "sort": "asc",
                            },
                            "response_variables": {"user_name": "data.user.name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                            "timeout_ms": 1000,
                            "tool_id": "tool_001",
                        }
                    ],
                }
            ],
            default_dynamic_variables={
                "company_name": "Retell Inc",
                "support_hours": "9 AM - 5 PM",
            },
            flex_mode=False,
            global_prompt="You are a helpful customer service agent.",
            is_transfer_cf=False,
            kb_config={
                "filter_score": 0.6,
                "top_k": 3,
            },
            knowledge_base_ids=["kb_001", "kb_002"],
            mcps=[
                {
                    "name": "name",
                    "url": "url",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "query_params": {
                        "index": "1",
                        "key": "value",
                    },
                    "timeout_ms": 0,
                }
            ],
            model_config={
                "backup": {
                    "model": "gpt-4.1",
                    "kick_in_timeout_ms": 300,
                    "tier": "standard",
                },
                "primary": {
                    "model": "gpt-4.1",
                    "tier": "standard",
                },
                "temperature": 0,
                "type": "cascading",
            },
            nodes=[
                {
                    "id": "start",
                    "instruction": {
                        "text": "Greet the customer and ask how you can help them.",
                        "type": "prompt",
                    },
                    "type": "conversation",
                    "allow_dtmf_interruption": True,
                    "always_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "boosted_keywords": ["string"],
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "display_position": {
                        "x": 0,
                        "y": 0,
                    },
                    "edges": [
                        {
                            "id": "edge_1",
                            "transition_condition": {
                                "prompt": "Customer wants to book appointment",
                                "type": "prompt",
                            },
                            "destination_node_id": "book_appointment",
                        }
                    ],
                    "else_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "excluded_as_needed_kb_ids": ["string"],
                    "excluded_kb_ids": ["string"],
                    "finetune_conversation_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                        }
                    ],
                    "finetune_transition_examples": [
                        {
                            "id": "id",
                            "transcript": [
                                {
                                    "content": "content",
                                    "role": "agent",
                                }
                            ],
                            "destination_node_id": "destination_node_id",
                        }
                    ],
                    "global_node_setting": {
                        "condition": "x",
                        "cool_down": 1,
                        "go_back_conditions": [
                            {
                                "id": "id",
                                "transition_condition": {
                                    "prompt": "x",
                                    "type": "prompt",
                                },
                                "destination_node_id": "destination_node_id",
                            }
                        ],
                        "negative_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                        "positive_finetune_examples": [
                            {
                                "transcript": [
                                    {
                                        "content": "content",
                                        "role": "agent",
                                    }
                                ]
                            }
                        ],
                    },
                    "interruption_sensitivity": 0,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        }
                    },
                    "name": "name",
                    "reminder_max_count": 0,
                    "reminder_trigger_ms": 1,
                    "responsiveness": 0,
                    "skip_response_edge": {
                        "id": "id",
                        "transition_condition": {
                            "prompt": "x",
                            "type": "prompt",
                        },
                        "destination_node_id": "destination_node_id",
                    },
                    "skippable": True,
                    "stt_mode": "fast",
                    "voice_speed": 0.5,
                }
            ],
            notes=[
                {
                    "id": "note_abc123",
                    "content": "Remember to handle edge cases here.",
                    "display_position": {
                        "x": 300,
                        "y": 150,
                    },
                    "size": {
                        "height": 100,
                        "width": 200,
                    },
                }
            ],
            start_node_id="start",
            start_speaker="agent",
            tools=[
                {
                    "name": "get_customer_info",
                    "type": "custom",
                    "url": "https://api.example.com/customer",
                    "args_at_root": True,
                    "description": "Get customer information from database",
                    "enable_typing_sound": True,
                    "execution_message_description": "execution_message_description",
                    "execution_message_type": "prompt",
                    "execution_status_variable": "execution_status_variable",
                    "headers": {"Authorization": "Bearer 1234567890"},
                    "max_retry": 0,
                    "method": "GET",
                    "parameter_type": "json",
                    "parameters": {
                        "properties": {},
                        "type": "object",
                        "additional_properties": True,
                        "required": ["string"],
                    },
                    "query_params": {
                        "page": "1",
                        "sort": "asc",
                    },
                    "response_variables": {"user_name": "data.user.name"},
                    "speak_after_execution": True,
                    "speak_before_execution": True,
                    "speak_during_execution": True,
                    "timeout_ms": 1000,
                    "tool_id": "tool_001",
                }
            ],
        )
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRetell) -> None:
        response = await async_client.conversation_flow.with_raw_response.update(
            conversation_flow_id="conversation_flow_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = await response.parse()
        assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRetell) -> None:
        async with async_client.conversation_flow.with_streaming_response.update(
            conversation_flow_id="conversation_flow_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = await response.parse()
            assert_matches_type(ConversationFlowResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_flow_id` but received ''"):
            await async_client.conversation_flow.with_raw_response.update(
                conversation_flow_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.list()
        assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.list(
            limit=1000,
            pagination_key="pagination_key",
            sort_order="ascending",
        )
        assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRetell) -> None:
        response = await async_client.conversation_flow.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = await response.parse()
        assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRetell) -> None:
        async with async_client.conversation_flow.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = await response.parse()
            assert_matches_type(ConversationFlowListResponse, conversation_flow, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.delete(
            conversation_flow_id="conversation_flow_id",
        )
        assert conversation_flow is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncRetell) -> None:
        conversation_flow = await async_client.conversation_flow.delete(
            conversation_flow_id="conversation_flow_id",
            force_delete=True,
        )
        assert conversation_flow is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRetell) -> None:
        response = await async_client.conversation_flow.with_raw_response.delete(
            conversation_flow_id="conversation_flow_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        conversation_flow = await response.parse()
        assert conversation_flow is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRetell) -> None:
        async with async_client.conversation_flow.with_streaming_response.delete(
            conversation_flow_id="conversation_flow_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            conversation_flow = await response.parse()
            assert conversation_flow is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_flow_id` but received ''"):
            await async_client.conversation_flow.with_raw_response.delete(
                conversation_flow_id="",
            )
