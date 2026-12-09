# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from retell import Retell, AsyncRetell
from tests.utils import assert_matches_type
from retell.types import (
    ChatAgentResponse,
    ChatAgentListResponse,
    ChatAgentCreateVersionResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestChatAgent:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Retell) -> None:
        chat_agent = client.chat_agent.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
            },
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Retell) -> None:
        chat_agent = client.chat_agent.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
                "version": 0,
            },
            agent_name="Jarvis",
            auto_close_message="Thank you for chatting. The conversation has ended.",
            contact_memory_config={
                "enable_read": True,
                "enable_update": True,
            },
            data_storage_retention_days=30,
            data_storage_setting="everything",
            end_chat_after_silence_ms=3600000,
            guardrail_config={
                "input_topics": ["platform_integrity_jailbreaking"],
                "output_topics": ["harassment"],
            },
            handbook_config={
                "ai_disclosure": {"custom_prompt": "custom_prompt"},
                "conversational": {"custom_prompt": "custom_prompt"},
                "customer_support": {"custom_prompt": "custom_prompt"},
                "high_empathy": {"custom_prompt": "custom_prompt"},
                "scope_boundaries": {"custom_prompt": "custom_prompt"},
            },
            language="en-US",
            opt_in_signed_url=True,
            pii_config={
                "categories": ["person_name"],
                "mode": "post_call",
            },
            post_chat_analysis_data=[
                {
                    "description": "The name of the customer.",
                    "name": "customer_name",
                    "type": "string",
                    "conditional_prompt": "conditional_prompt",
                    "examples": ["John Doe", "Jane Smith"],
                    "required": True,
                }
            ],
            post_chat_analysis_model="gpt-4.1-mini",
            post_session_tools=[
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
            pre_session_tools=[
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
            signed_url_expiration_ms=86400000,
            timezone="America/New_York",
            version_title="Production hotfix",
            webhook_events=["chat_started"],
            webhook_timeout_ms=10000,
            webhook_url="https://webhook-url-here",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Retell) -> None:
        chat_agent = client.chat_agent.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Retell) -> None:
        chat_agent = client.chat_agent.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
            version="latest_published",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.chat_agent.with_raw_response.retrieve(
                agent_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Retell) -> None:
        chat_agent = client.chat_agent.update(
            agent_id="16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Retell) -> None:
        chat_agent = client.chat_agent.update(
            agent_id="16b980523634a6dc504898cda492e939",
            version="latest_published",
            agent_name="Jarvis",
            auto_close_message="Thank you for chatting. The conversation has ended.",
            contact_memory_config={
                "enable_read": True,
                "enable_update": True,
            },
            data_storage_retention_days=30,
            data_storage_setting="everything",
            end_chat_after_silence_ms=3600000,
            guardrail_config={
                "input_topics": ["platform_integrity_jailbreaking"],
                "output_topics": ["harassment"],
            },
            handbook_config={
                "ai_disclosure": {"custom_prompt": "custom_prompt"},
                "conversational": {"custom_prompt": "custom_prompt"},
                "customer_support": {"custom_prompt": "custom_prompt"},
                "high_empathy": {"custom_prompt": "custom_prompt"},
                "scope_boundaries": {"custom_prompt": "custom_prompt"},
            },
            language="en-US",
            opt_in_signed_url=True,
            pii_config={
                "categories": ["person_name"],
                "mode": "post_call",
            },
            post_chat_analysis_data=[
                {
                    "description": "The name of the customer.",
                    "name": "customer_name",
                    "type": "string",
                    "conditional_prompt": "conditional_prompt",
                    "examples": ["John Doe", "Jane Smith"],
                    "required": True,
                }
            ],
            post_chat_analysis_model="gpt-4.1-mini",
            post_session_tools=[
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
            pre_session_tools=[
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
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
                "version": 0,
            },
            signed_url_expiration_ms=86400000,
            timezone="America/New_York",
            version_title="Production hotfix",
            webhook_events=["chat_started"],
            webhook_timeout_ms=10000,
            webhook_url="https://webhook-url-here",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.update(
            agent_id="16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.update(
            agent_id="16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.chat_agent.with_raw_response.update(
                agent_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Retell) -> None:
        chat_agent = client.chat_agent.list()
        assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Retell) -> None:
        chat_agent = client.chat_agent.list(
            limit=1000,
            pagination_key="pagination_key",
            sort_order="ascending",
            filter_criteria={
                "channel": {
                    "op": "eq",
                    "type": "string",
                    "value": "voice",
                },
                "is_transfer_agent": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "query": "query",
            },
        )
        assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Retell) -> None:
        chat_agent = client.chat_agent.delete(
            "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.delete(
            "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.delete(
            "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert chat_agent is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.chat_agent.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_version(self, client: Retell) -> None:
        chat_agent = client.chat_agent.create_version(
            agent_id="agent_xxx",
            base_version=12,
        )
        assert_matches_type(ChatAgentCreateVersionResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_version(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.create_version(
            agent_id="agent_xxx",
            base_version=12,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert_matches_type(ChatAgentCreateVersionResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_version(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.create_version(
            agent_id="agent_xxx",
            base_version=12,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert_matches_type(ChatAgentCreateVersionResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create_version(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.chat_agent.with_raw_response.create_version(
                agent_id="",
                base_version=12,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_version(self, client: Retell) -> None:
        chat_agent = client.chat_agent.delete_version(
            agent_id="agent_xxx",
            version=1,
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete_version(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.delete_version(
            agent_id="agent_xxx",
            version=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete_version(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.delete_version(
            agent_id="agent_xxx",
            version=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert chat_agent is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete_version(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.chat_agent.with_raw_response.delete_version(
                agent_id="",
                version=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_publish(self, client: Retell) -> None:
        chat_agent = client.chat_agent.publish(
            agent_id="agent_xxx",
            version=15,
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_publish_with_all_params(self, client: Retell) -> None:
        chat_agent = client.chat_agent.publish(
            agent_id="agent_xxx",
            version=15,
            version_description="Hotfix for transfer timeout",
            version_title="Hotfix",
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_publish(self, client: Retell) -> None:
        response = client.chat_agent.with_raw_response.publish(
            agent_id="agent_xxx",
            version=15,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = response.parse()
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_publish(self, client: Retell) -> None:
        with client.chat_agent.with_streaming_response.publish(
            agent_id="agent_xxx",
            version=15,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = response.parse()
            assert chat_agent is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_publish(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.chat_agent.with_raw_response.publish(
                agent_id="",
                version=15,
            )


class TestAsyncChatAgent:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
            },
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
                "version": 0,
            },
            agent_name="Jarvis",
            auto_close_message="Thank you for chatting. The conversation has ended.",
            contact_memory_config={
                "enable_read": True,
                "enable_update": True,
            },
            data_storage_retention_days=30,
            data_storage_setting="everything",
            end_chat_after_silence_ms=3600000,
            guardrail_config={
                "input_topics": ["platform_integrity_jailbreaking"],
                "output_topics": ["harassment"],
            },
            handbook_config={
                "ai_disclosure": {"custom_prompt": "custom_prompt"},
                "conversational": {"custom_prompt": "custom_prompt"},
                "customer_support": {"custom_prompt": "custom_prompt"},
                "high_empathy": {"custom_prompt": "custom_prompt"},
                "scope_boundaries": {"custom_prompt": "custom_prompt"},
            },
            language="en-US",
            opt_in_signed_url=True,
            pii_config={
                "categories": ["person_name"],
                "mode": "post_call",
            },
            post_chat_analysis_data=[
                {
                    "description": "The name of the customer.",
                    "name": "customer_name",
                    "type": "string",
                    "conditional_prompt": "conditional_prompt",
                    "examples": ["John Doe", "Jane Smith"],
                    "required": True,
                }
            ],
            post_chat_analysis_model="gpt-4.1-mini",
            post_session_tools=[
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
            pre_session_tools=[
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
            signed_url_expiration_ms=86400000,
            timezone="America/New_York",
            version_title="Production hotfix",
            webhook_events=["chat_started"],
            webhook_timeout_ms=10000,
            webhook_url="https://webhook-url-here",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.create(
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
            version="latest_published",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.retrieve(
            agent_id="16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.chat_agent.with_raw_response.retrieve(
                agent_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.update(
            agent_id="16b980523634a6dc504898cda492e939",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.update(
            agent_id="16b980523634a6dc504898cda492e939",
            version="latest_published",
            agent_name="Jarvis",
            auto_close_message="Thank you for chatting. The conversation has ended.",
            contact_memory_config={
                "enable_read": True,
                "enable_update": True,
            },
            data_storage_retention_days=30,
            data_storage_setting="everything",
            end_chat_after_silence_ms=3600000,
            guardrail_config={
                "input_topics": ["platform_integrity_jailbreaking"],
                "output_topics": ["harassment"],
            },
            handbook_config={
                "ai_disclosure": {"custom_prompt": "custom_prompt"},
                "conversational": {"custom_prompt": "custom_prompt"},
                "customer_support": {"custom_prompt": "custom_prompt"},
                "high_empathy": {"custom_prompt": "custom_prompt"},
                "scope_boundaries": {"custom_prompt": "custom_prompt"},
            },
            language="en-US",
            opt_in_signed_url=True,
            pii_config={
                "categories": ["person_name"],
                "mode": "post_call",
            },
            post_chat_analysis_data=[
                {
                    "description": "The name of the customer.",
                    "name": "customer_name",
                    "type": "string",
                    "conditional_prompt": "conditional_prompt",
                    "examples": ["John Doe", "Jane Smith"],
                    "required": True,
                }
            ],
            post_chat_analysis_model="gpt-4.1-mini",
            post_session_tools=[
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
            pre_session_tools=[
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
            response_engine={
                "llm_id": "llm_234sdertfsdsfsdf",
                "type": "retell-llm",
                "version": 0,
            },
            signed_url_expiration_ms=86400000,
            timezone="America/New_York",
            version_title="Production hotfix",
            webhook_events=["chat_started"],
            webhook_timeout_ms=10000,
            webhook_url="https://webhook-url-here",
        )
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.update(
            agent_id="16b980523634a6dc504898cda492e939",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.update(
            agent_id="16b980523634a6dc504898cda492e939",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert_matches_type(ChatAgentResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.chat_agent.with_raw_response.update(
                agent_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.list()
        assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.list(
            limit=1000,
            pagination_key="pagination_key",
            sort_order="ascending",
            filter_criteria={
                "channel": {
                    "op": "eq",
                    "type": "string",
                    "value": "voice",
                },
                "is_transfer_agent": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "query": "query",
            },
        )
        assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert_matches_type(ChatAgentListResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.delete(
            "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.delete(
            "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.delete(
            "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert chat_agent is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.chat_agent.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_version(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.create_version(
            agent_id="agent_xxx",
            base_version=12,
        )
        assert_matches_type(ChatAgentCreateVersionResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_version(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.create_version(
            agent_id="agent_xxx",
            base_version=12,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert_matches_type(ChatAgentCreateVersionResponse, chat_agent, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_version(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.create_version(
            agent_id="agent_xxx",
            base_version=12,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert_matches_type(ChatAgentCreateVersionResponse, chat_agent, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create_version(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.chat_agent.with_raw_response.create_version(
                agent_id="",
                base_version=12,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_version(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.delete_version(
            agent_id="agent_xxx",
            version=1,
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete_version(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.delete_version(
            agent_id="agent_xxx",
            version=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete_version(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.delete_version(
            agent_id="agent_xxx",
            version=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert chat_agent is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete_version(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.chat_agent.with_raw_response.delete_version(
                agent_id="",
                version=1,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_publish(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.publish(
            agent_id="agent_xxx",
            version=15,
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_publish_with_all_params(self, async_client: AsyncRetell) -> None:
        chat_agent = await async_client.chat_agent.publish(
            agent_id="agent_xxx",
            version=15,
            version_description="Hotfix for transfer timeout",
            version_title="Hotfix",
        )
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_publish(self, async_client: AsyncRetell) -> None:
        response = await async_client.chat_agent.with_raw_response.publish(
            agent_id="agent_xxx",
            version=15,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        chat_agent = await response.parse()
        assert chat_agent is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_publish(self, async_client: AsyncRetell) -> None:
        async with async_client.chat_agent.with_streaming_response.publish(
            agent_id="agent_xxx",
            version=15,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            chat_agent = await response.parse()
            assert chat_agent is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_publish(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.chat_agent.with_raw_response.publish(
                agent_id="",
                version=15,
            )
