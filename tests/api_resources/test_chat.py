# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from retell import Retell, AsyncRetell
from tests.utils import assert_matches_type
from retell.types import (
    ChatResponse,
    ChatListResponse,
    ChatRecordMessageResponse,
    ChatCreateChatCompletionResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestChat:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Retell) -> None:
        chat = client.chat.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Retell) -> None:
        chat = client.chat.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "auto_close_message": "Thank you for chatting. The conversation has ended.",
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "end_chat_after_silence_ms": 3600000,
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                    },
                    "language": "en-US",
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_chat_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_chat_analysis_model": "gpt-4.1-mini",
                    "post_session_tools": [
                        {
                            "app_id": "app_id",
                            "app_tool_template_name": "app_tool_template_name",
                            "name": "name",
                            "provider": "provider",
                            "type": "integration_app",
                            "condition": {
                                "equations": [
                                    {
                                        "left": "left",
                                        "operator": "==",
                                        "right": "right",
                                    }
                                ],
                                "operator": "||",
                                "type": "equation",
                            },
                            "depends_on": ["string"],
                            "description": "description",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "output_selection": {
                                "mode": "all",
                                "fields": ["string"],
                            },
                            "parameters": [
                                {
                                    "properties": {},
                                    "type": "object",
                                    "additional_properties": True,
                                    "required": ["string"],
                                }
                            ],
                            "response_variables": {"contact_first_name": "data.first_name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                        }
                    ],
                    "pre_session_tools": [
                        {
                            "app_id": "app_id",
                            "app_tool_template_name": "app_tool_template_name",
                            "name": "name",
                            "provider": "provider",
                            "type": "integration_app",
                            "depends_on": ["string"],
                            "description": "description",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "output_selection": {
                                "mode": "all",
                                "fields": ["string"],
                            },
                            "parameters": [
                                {
                                    "properties": {},
                                    "type": "object",
                                    "additional_properties": True,
                                    "required": ["string"],
                                }
                            ],
                            "response_variables": {"contact_first_name": "data.first_name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                        }
                    ],
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "signed_url_expiration_ms": 86400000,
                    "timezone": "America/New_York",
                    "version_title": "Production hotfix",
                    "webhook_events": ["chat_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
                        "backup": {},
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        },
                        "temperature": 0,
                        "type": "cascading",
                    },
                    "start_speaker": "user",
                },
                "retell_llm": {
                    "begin_message": "begin_message",
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
                        "backup": {},
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        },
                        "temperature": 0,
                        "type": "cascading",
                    },
                    "start_speaker": "user",
                },
            },
            agent_version="latest_published",
            metadata={},
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Retell) -> None:
        response = client.chat.with_raw_response.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Retell) -> None:
        with client.chat.with_streaming_response.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Retell) -> None:
        chat = client.chat.retrieve(
            "16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Retell) -> None:
        response = client.chat.with_raw_response.retrieve(
            "16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Retell) -> None:
        with client.chat.with_streaming_response.retrieve(
            "16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chat.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Retell) -> None:
        chat = client.chat.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Retell) -> None:
        chat = client.chat.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
            custom_attributes={
                "custom_attribute_1": "value1",
                "custom_attribute_2": "value2",
            },
            data_storage_setting="everything",
            metadata={
                "customer_id": "cust_123",
                "notes": "Follow-up required",
            },
            override_dynamic_variables={"additional_discount": "15%"},
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Retell) -> None:
        response = client.chat.with_raw_response.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Retell) -> None:
        with client.chat.with_streaming_response.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chat.with_raw_response.update(
                chat_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Retell) -> None:
        chat = client.chat.list()
        assert_matches_type(ChatListResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Retell) -> None:
        chat = client.chat.list(
            filter_criteria={
                "agent": [
                    {
                        "agent_id": "x",
                        "version": [0],
                    }
                ],
                "agent_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "agent_tag": {
                    "op": "in",
                    "type": "enum",
                    "value": ["string"],
                },
                "chat_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "chat_status": {
                    "op": "in",
                    "type": "enum",
                    "value": ["ongoing"],
                },
                "chat_successful": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "chat_type": {
                    "op": "in",
                    "type": "enum",
                    "value": ["api_chat"],
                },
                "combined_cost": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "custom_analysis_data": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "custom_attributes": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "data_storage_setting": {
                    "op": "in",
                    "type": "enum",
                    "value": ["everything"],
                },
                "direction": {
                    "op": "in",
                    "type": "enum",
                    "value": ["inbound"],
                },
                "disconnection_reason": {
                    "op": "in",
                    "type": "enum",
                    "value": ["user_hangup"],
                },
                "duration_ms": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "end_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "is_escalated": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "start_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "user_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "user_sentiment": {
                    "op": "in",
                    "type": "enum",
                    "value": ["Negative"],
                },
            },
            include_total=True,
            limit=1000,
            pagination_key="pagination_key",
            skip=0,
            sort_order="ascending",
        )
        assert_matches_type(ChatListResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Retell) -> None:
        response = client.chat.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatListResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Retell) -> None:
        with client.chat.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatListResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Retell) -> None:
        chat = client.chat.delete(
            "16b980523634a6dc504898cda492e939",
        )
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Retell) -> None:
        response = client.chat.with_raw_response.delete(
            "16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Retell) -> None:
        with client.chat.with_streaming_response.delete(
            "16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert chat is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chat.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_chat_completion(self, client: Retell) -> None:
        chat = client.chat.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
        )
        assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_chat_completion_with_all_params(self, client: Retell) -> None:
        chat = client.chat.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
            idempotency_key="x",
        )
        assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_chat_completion(self, client: Retell) -> None:
        response = client.chat.with_raw_response.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_chat_completion(self, client: Retell) -> None:
        with client.chat.with_streaming_response.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_sms_chat(self, client: Retell) -> None:
        chat = client.chat.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_sms_chat_with_all_params(self, client: Retell) -> None:
        chat = client.chat.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
            honor_internal_dnc=True,
            metadata={},
            override_agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            override_agent_version="latest_published",
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_sms_chat(self, client: Retell) -> None:
        response = client.chat.with_raw_response.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_sms_chat(self, client: Retell) -> None:
        with client.chat.with_streaming_response.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_end(self, client: Retell) -> None:
        chat = client.chat.end(
            "16b980523634a6dc504898cda492e939",
        )
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_end(self, client: Retell) -> None:
        response = client.chat.with_raw_response.end(
            "16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_end(self, client: Retell) -> None:
        with client.chat.with_streaming_response.end(
            "16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert chat is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_end(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chat.with_raw_response.end(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_record_message_overload_1(self, client: Retell) -> None:
        chat = client.chat.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="user",
        )
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_record_message_overload_1(self, client: Retell) -> None:
        response = client.chat.with_raw_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="user",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_record_message_overload_1(self, client: Retell) -> None:
        with client.chat.with_streaming_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="user",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_record_message_overload_1(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chat.with_raw_response.record_message(
                chat_id="",
                idempotency_key="x",
                message="x",
                role="user",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_record_message_overload_2(self, client: Retell) -> None:
        chat = client.chat.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
        )
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_record_message_with_all_params_overload_2(self, client: Retell) -> None:
        chat = client.chat.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
            metadata={"transfer_target_name": "transfer_target_name"},
        )
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_record_message_overload_2(self, client: Retell) -> None:
        response = client.chat.with_raw_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_record_message_overload_2(self, client: Retell) -> None:
        with client.chat.with_streaming_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_record_message_overload_2(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chat.with_raw_response.record_message(
                chat_id="",
                idempotency_key="x",
                message="x",
                role="transfer_target",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_rerun_analysis(self, client: Retell) -> None:
        chat = client.chat.rerun_analysis(
            "chat_16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_rerun_analysis(self, client: Retell) -> None:
        response = client.chat.with_raw_response.rerun_analysis(
            "chat_16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_rerun_analysis(self, client: Retell) -> None:
        with client.chat.with_streaming_response.rerun_analysis(
            "chat_16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_rerun_analysis(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            client.chat.with_raw_response.rerun_analysis(
                "",
            )


class TestAsyncChat:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "auto_close_message": "Thank you for chatting. The conversation has ended.",
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "end_chat_after_silence_ms": 3600000,
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                    },
                    "language": "en-US",
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_chat_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_chat_analysis_model": "gpt-4.1-mini",
                    "post_session_tools": [
                        {
                            "app_id": "app_id",
                            "app_tool_template_name": "app_tool_template_name",
                            "name": "name",
                            "provider": "provider",
                            "type": "integration_app",
                            "condition": {
                                "equations": [
                                    {
                                        "left": "left",
                                        "operator": "==",
                                        "right": "right",
                                    }
                                ],
                                "operator": "||",
                                "type": "equation",
                            },
                            "depends_on": ["string"],
                            "description": "description",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "output_selection": {
                                "mode": "all",
                                "fields": ["string"],
                            },
                            "parameters": [
                                {
                                    "properties": {},
                                    "type": "object",
                                    "additional_properties": True,
                                    "required": ["string"],
                                }
                            ],
                            "response_variables": {"contact_first_name": "data.first_name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                        }
                    ],
                    "pre_session_tools": [
                        {
                            "app_id": "app_id",
                            "app_tool_template_name": "app_tool_template_name",
                            "name": "name",
                            "provider": "provider",
                            "type": "integration_app",
                            "depends_on": ["string"],
                            "description": "description",
                            "enable_typing_sound": True,
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "execution_status_variable": "execution_status_variable",
                            "output_selection": {
                                "mode": "all",
                                "fields": ["string"],
                            },
                            "parameters": [
                                {
                                    "properties": {},
                                    "type": "object",
                                    "additional_properties": True,
                                    "required": ["string"],
                                }
                            ],
                            "response_variables": {"contact_first_name": "data.first_name"},
                            "speak_after_execution": True,
                            "speak_before_execution": True,
                            "speak_during_execution": True,
                        }
                    ],
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "signed_url_expiration_ms": 86400000,
                    "timezone": "America/New_York",
                    "version_title": "Production hotfix",
                    "webhook_events": ["chat_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
                        "backup": {},
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        },
                        "temperature": 0,
                        "type": "cascading",
                    },
                    "start_speaker": "user",
                },
                "retell_llm": {
                    "begin_message": "begin_message",
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
                        "backup": {},
                        "primary": {
                            "model": "gpt-4.1",
                            "tier": "standard",
                        },
                        "temperature": 0,
                        "type": "cascading",
                    },
                    "start_speaker": "user",
                },
            },
            agent_version="latest_published",
            metadata={},
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.create(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.retrieve(
            "16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.retrieve(
            "16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.retrieve(
            "16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chat.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
            custom_attributes={
                "custom_attribute_1": "value1",
                "custom_attribute_2": "value2",
            },
            data_storage_setting="everything",
            metadata={
                "customer_id": "cust_123",
                "notes": "Follow-up required",
            },
            override_dynamic_variables={"additional_discount": "15%"},
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.update(
            chat_id="chat_98c1a2157aa0559144d67bb0729",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chat.with_raw_response.update(
                chat_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.list()
        assert_matches_type(ChatListResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.list(
            filter_criteria={
                "agent": [
                    {
                        "agent_id": "x",
                        "version": [0],
                    }
                ],
                "agent_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "agent_tag": {
                    "op": "in",
                    "type": "enum",
                    "value": ["string"],
                },
                "chat_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "chat_status": {
                    "op": "in",
                    "type": "enum",
                    "value": ["ongoing"],
                },
                "chat_successful": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "chat_type": {
                    "op": "in",
                    "type": "enum",
                    "value": ["api_chat"],
                },
                "combined_cost": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "custom_analysis_data": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "custom_attributes": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "data_storage_setting": {
                    "op": "in",
                    "type": "enum",
                    "value": ["everything"],
                },
                "direction": {
                    "op": "in",
                    "type": "enum",
                    "value": ["inbound"],
                },
                "disconnection_reason": {
                    "op": "in",
                    "type": "enum",
                    "value": ["user_hangup"],
                },
                "duration_ms": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "end_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "is_escalated": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "start_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "user_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "user_sentiment": {
                    "op": "in",
                    "type": "enum",
                    "value": ["Negative"],
                },
            },
            include_total=True,
            limit=1000,
            pagination_key="pagination_key",
            skip=0,
            sort_order="ascending",
        )
        assert_matches_type(ChatListResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatListResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatListResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.delete(
            "16b980523634a6dc504898cda492e939",
        )
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.delete(
            "16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.delete(
            "16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert chat is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chat.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_chat_completion(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
        )
        assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_chat_completion_with_all_params(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
            idempotency_key="x",
        )
        assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_chat_completion(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_chat_completion(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.create_chat_completion(
            chat_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            content="hi how are you doing?",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatCreateChatCompletionResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_sms_chat(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_sms_chat_with_all_params(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
            honor_internal_dnc=True,
            metadata={},
            override_agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            override_agent_version="latest_published",
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_sms_chat(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_sms_chat(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.create_sms_chat(
            from_number="+12137771234",
            to_number="+14155551234",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_end(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.end(
            "16b980523634a6dc504898cda492e939",
        )
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_end(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.end(
            "16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert chat is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_end(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.end(
            "16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert chat is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_end(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chat.with_raw_response.end(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_record_message_overload_1(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="user",
        )
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_record_message_overload_1(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="user",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_record_message_overload_1(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="user",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_record_message_overload_1(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chat.with_raw_response.record_message(
                chat_id="",
                idempotency_key="x",
                message="x",
                role="user",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_record_message_overload_2(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
        )
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_record_message_with_all_params_overload_2(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
            metadata={"transfer_target_name": "transfer_target_name"},
        )
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_record_message_overload_2(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_record_message_overload_2(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.record_message(
            chat_id="chat_id",
            idempotency_key="x",
            message="x",
            role="transfer_target",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatRecordMessageResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_record_message_overload_2(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chat.with_raw_response.record_message(
                chat_id="",
                idempotency_key="x",
                message="x",
                role="transfer_target",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_rerun_analysis(self, async_client: AsyncRetell) -> None:
        chat = await async_client.chat.rerun_analysis(
            "chat_16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_rerun_analysis(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat.with_raw_response.rerun_analysis(
            "chat_16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat = await response.parse()
        assert_matches_type(ChatResponse, chat, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_rerun_analysis(self, async_client: AsyncRetell) -> None:
        async with async_client.chat.with_streaming_response.rerun_analysis(
            "chat_16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat = await response.parse()
            assert_matches_type(ChatResponse, chat, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_rerun_analysis(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `chat_id` but received ''"):
            await async_client.chat.with_raw_response.rerun_analysis(
                "",
            )
