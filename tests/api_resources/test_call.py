# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from retell import Retell, AsyncRetell
from tests.utils import assert_matches_type
from retell.types import (
    CallResponse,
    CallListResponse,
    PhoneCallResponse,
    CreateWebCallResponse,
    CallListenLiveResponse,
    CallUpdateLiveResponse,
    CallTakeOverLiveResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCall:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Retell) -> None:
        call = client.call.retrieve(
            "119c3f8e47135a29e65947eeb34cf12d",
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Retell) -> None:
        response = client.call.with_raw_response.retrieve(
            "119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Retell) -> None:
        with client.call.with_streaming_response.retrieve(
            "119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Retell) -> None:
        call = client.call.update(
            call_id="call_a4441234567890777c4a4a123e6",
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Retell) -> None:
        call = client.call.update(
            call_id="call_a4441234567890777c4a4a123e6",
            custom_attributes={
                "custom_attribute_1": "value1",
                "custom_attribute_2": "value2",
            },
            data_storage_setting="everything_except_pii",
            metadata={
                "customer_id": "cust_123",
                "notes": "Follow-up required",
            },
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Retell) -> None:
        response = client.call.with_raw_response.update(
            call_id="call_a4441234567890777c4a4a123e6",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Retell) -> None:
        with client.call.with_streaming_response.update(
            call_id="call_a4441234567890777c4a4a123e6",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.update(
                call_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Retell) -> None:
        call = client.call.list()
        assert_matches_type(CallListResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Retell) -> None:
        call = client.call.list(
            filter_criteria={
                "agent": [
                    {
                        "agent_id": "x",
                        "version": [0],
                    }
                ],
                "agent_tag": {
                    "op": "in",
                    "type": "enum",
                    "value": ["string"],
                },
                "batch_call_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "call_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "call_status": {
                    "op": "in",
                    "type": "enum",
                    "value": ["not_connected"],
                },
                "call_successful": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "call_type": {
                    "op": "in",
                    "type": "enum",
                    "value": ["web_call"],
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
                "dynamic_variables": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "e2e_latency_p50": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "end_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "from_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "in_voicemail": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "metadata": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "start_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "to_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "tool_calls": [
                    {
                        "latency_ms": {
                            "op": "eq",
                            "type": "number",
                            "value": 0,
                        },
                        "name": "name",
                        "success": {
                            "op": "eq",
                            "type": "boolean",
                            "value": True,
                        },
                        "type": "type",
                    }
                ],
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
        assert_matches_type(CallListResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Retell) -> None:
        response = client.call.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallListResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Retell) -> None:
        with client.call.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallListResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Retell) -> None:
        call = client.call.delete(
            "119c3f8e47135a29e65947eeb34cf12d",
        )
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Retell) -> None:
        response = client.call.with_raw_response.delete(
            "119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Retell) -> None:
        with client.call.with_streaming_response.delete(
            "119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert call is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_phone_call(self, client: Retell) -> None:
        call = client.call.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_phone_call_with_all_params(self, client: Retell) -> None:
        call = client.call.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "allow_dtmf_interruption": False,
                    "allow_user_dtmf": True,
                    "ambient_sound": "coffee-shop",
                    "ambient_sound_volume": 1,
                    "backchannel_frequency": 0.9,
                    "backchannel_words": ["yeah", "uh-huh"],
                    "begin_message_delay_ms": 1000,
                    "boosted_keywords": ["retell", "kroger"],
                    "call_screening_option": {
                        "agent_identity": "Acme Health scheduling team",
                        "call_purpose": "confirming your appointment for tomorrow",
                    },
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "custom_ambient_sound_asset_id": "asset_abc123def456",
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "denoising_enhancement_level": 0.8,
                    "denoising_mode": "noise-cancellation",
                    "enable_backchannel": True,
                    "enable_colloquial_model": True,
                    "enable_dnc_detection": False,
                    "enable_dynamic_responsiveness": True,
                    "enable_dynamic_voice_speed": True,
                    "enable_expressive_mode": True,
                    "end_call_after_silence_ms": 600000,
                    "expressive_emotion_tags": ["empathetic", "excited", "sigh", "clear throat", "emphasis"],
                    "expressive_mode_prompt": "Use [sigh] for thoughtful pauses and [excited] for good news.",
                    "fallback_voice_ids": ["cartesia-Cimo", "minimax-Cimo"],
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "echo_verification": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "nato_phonetic_alphabet": {"custom_prompt": "custom_prompt"},
                        "natural_filler_words": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                        "smart_matching": {"custom_prompt": "custom_prompt"},
                        "speech_normalization": {"custom_prompt": "custom_prompt"},
                    },
                    "interruption_sensitivity": 1,
                    "ivr_option": {
                        "action": {"type": "hangup"},
                        "detection_prompt": "detection_prompt",
                    },
                    "language": "en-US",
                    "max_call_duration_ms": 3600000,
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_call_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_call_analysis_model": "gpt-4.1-mini",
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
                    "pronunciation_dictionary": [
                        {
                            "alphabet": "ipa",
                            "phoneme": "ˈæktʃuəli",
                            "word": "actually",
                        }
                    ],
                    "reminder_max_count": 2,
                    "reminder_trigger_ms": 10000,
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "responsiveness": 1,
                    "ring_duration_ms": 30000,
                    "signed_url_expiration_ms": 86400000,
                    "stt_mode": "fast",
                    "timezone": "America/New_York",
                    "user_dtmf_options": {
                        "digit_limit": 1,
                        "termination_key": "#",
                        "timeout_ms": 1000,
                    },
                    "version_description": "Customer support agent for handling product inquiries",
                    "version_title": "Production hotfix",
                    "vocab_specialization": "general",
                    "voice_id": "retell-Cimo",
                    "voice_model": "eleven_flash_v2",
                    "voice_speed": 1,
                    "voice_temperature": 1,
                    "voicemail_option": {
                        "action": {
                            "text": "Please give us a callback tomorrow at 10am.",
                            "type": "static_text",
                        },
                        "detection_prompt": "detection_prompt",
                    },
                    "volume": 1,
                    "webhook_events": ["call_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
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
                    "start_speaker": "agent",
                },
                "retell_llm": {
                    "allow_begin_message_interruption": False,
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "begin_message": "Hey I am a virtual assistant calling from Retell Hospital.",
                    "general_tools": [
                        {
                            "name": "end_call",
                            "type": "end_call",
                            "custom_sip_headers": {"foo": "string"},
                            "description": "End the call with user.",
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "speak_during_execution": True,
                        }
                    ],
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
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
                    "start_speaker": "user",
                },
            },
            custom_sip_headers={"X-Custom-Header": "Custom Value"},
            honor_internal_dnc=True,
            idempotency_key="idempotency_key",
            ignore_e164_validation=True,
            metadata={},
            override_agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            override_agent_version="latest_published",
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_phone_call(self, client: Retell) -> None:
        response = client.call.with_raw_response.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_phone_call(self, client: Retell) -> None:
        with client.call.with_streaming_response.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(PhoneCallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_web_call(self, client: Retell) -> None:
        call = client.call.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert_matches_type(CreateWebCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_web_call_with_all_params(self, client: Retell) -> None:
        call = client.call.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "allow_dtmf_interruption": False,
                    "allow_user_dtmf": True,
                    "ambient_sound": "coffee-shop",
                    "ambient_sound_volume": 1,
                    "backchannel_frequency": 0.9,
                    "backchannel_words": ["yeah", "uh-huh"],
                    "begin_message_delay_ms": 1000,
                    "boosted_keywords": ["retell", "kroger"],
                    "call_screening_option": {
                        "agent_identity": "Acme Health scheduling team",
                        "call_purpose": "confirming your appointment for tomorrow",
                    },
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "custom_ambient_sound_asset_id": "asset_abc123def456",
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "denoising_enhancement_level": 0.8,
                    "denoising_mode": "noise-cancellation",
                    "enable_backchannel": True,
                    "enable_colloquial_model": True,
                    "enable_dnc_detection": False,
                    "enable_dynamic_responsiveness": True,
                    "enable_dynamic_voice_speed": True,
                    "enable_expressive_mode": True,
                    "end_call_after_silence_ms": 600000,
                    "expressive_emotion_tags": ["empathetic", "excited", "sigh", "clear throat", "emphasis"],
                    "expressive_mode_prompt": "Use [sigh] for thoughtful pauses and [excited] for good news.",
                    "fallback_voice_ids": ["cartesia-Cimo", "minimax-Cimo"],
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "echo_verification": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "nato_phonetic_alphabet": {"custom_prompt": "custom_prompt"},
                        "natural_filler_words": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                        "smart_matching": {"custom_prompt": "custom_prompt"},
                        "speech_normalization": {"custom_prompt": "custom_prompt"},
                    },
                    "interruption_sensitivity": 1,
                    "ivr_option": {
                        "action": {"type": "hangup"},
                        "detection_prompt": "detection_prompt",
                    },
                    "language": "en-US",
                    "max_call_duration_ms": 3600000,
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_call_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_call_analysis_model": "gpt-4.1-mini",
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
                    "pronunciation_dictionary": [
                        {
                            "alphabet": "ipa",
                            "phoneme": "ˈæktʃuəli",
                            "word": "actually",
                        }
                    ],
                    "reminder_max_count": 2,
                    "reminder_trigger_ms": 10000,
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "responsiveness": 1,
                    "ring_duration_ms": 30000,
                    "signed_url_expiration_ms": 86400000,
                    "stt_mode": "fast",
                    "timezone": "America/New_York",
                    "user_dtmf_options": {
                        "digit_limit": 1,
                        "termination_key": "#",
                        "timeout_ms": 1000,
                    },
                    "version_description": "Customer support agent for handling product inquiries",
                    "version_title": "Production hotfix",
                    "vocab_specialization": "general",
                    "voice_id": "retell-Cimo",
                    "voice_model": "eleven_flash_v2",
                    "voice_speed": 1,
                    "voice_temperature": 1,
                    "voicemail_option": {
                        "action": {
                            "text": "Please give us a callback tomorrow at 10am.",
                            "type": "static_text",
                        },
                        "detection_prompt": "detection_prompt",
                    },
                    "volume": 1,
                    "webhook_events": ["call_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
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
                    "start_speaker": "agent",
                },
                "retell_llm": {
                    "allow_begin_message_interruption": False,
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "begin_message": "Hey I am a virtual assistant calling from Retell Hospital.",
                    "general_tools": [
                        {
                            "name": "end_call",
                            "type": "end_call",
                            "custom_sip_headers": {"foo": "string"},
                            "description": "End the call with user.",
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "speak_during_execution": True,
                        }
                    ],
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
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
                    "start_speaker": "user",
                },
            },
            agent_version="latest_published",
            current_node_id="collect_info",
            current_state="information_collection",
            metadata={},
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(CreateWebCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_web_call(self, client: Retell) -> None:
        response = client.call.with_raw_response.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CreateWebCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_web_call(self, client: Retell) -> None:
        with client.call.with_streaming_response.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CreateWebCallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_listen_live(self, client: Retell) -> None:
        call = client.call.listen_live(
            "119c3f8e47135a29e65947eeb34cf12d",
        )
        assert_matches_type(CallListenLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_listen_live(self, client: Retell) -> None:
        response = client.call.with_raw_response.listen_live(
            "119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallListenLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_listen_live(self, client: Retell) -> None:
        with client.call.with_streaming_response.listen_live(
            "119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallListenLiveResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_listen_live(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.listen_live(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_register_phone_call(self, client: Retell) -> None:
        call = client.call.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_register_phone_call_with_all_params(self, client: Retell) -> None:
        call = client.call.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "allow_dtmf_interruption": False,
                    "allow_user_dtmf": True,
                    "ambient_sound": "coffee-shop",
                    "ambient_sound_volume": 1,
                    "backchannel_frequency": 0.9,
                    "backchannel_words": ["yeah", "uh-huh"],
                    "begin_message_delay_ms": 1000,
                    "boosted_keywords": ["retell", "kroger"],
                    "call_screening_option": {
                        "agent_identity": "Acme Health scheduling team",
                        "call_purpose": "confirming your appointment for tomorrow",
                    },
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "custom_ambient_sound_asset_id": "asset_abc123def456",
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "denoising_enhancement_level": 0.8,
                    "denoising_mode": "noise-cancellation",
                    "enable_backchannel": True,
                    "enable_colloquial_model": True,
                    "enable_dnc_detection": False,
                    "enable_dynamic_responsiveness": True,
                    "enable_dynamic_voice_speed": True,
                    "enable_expressive_mode": True,
                    "end_call_after_silence_ms": 600000,
                    "expressive_emotion_tags": ["empathetic", "excited", "sigh", "clear throat", "emphasis"],
                    "expressive_mode_prompt": "Use [sigh] for thoughtful pauses and [excited] for good news.",
                    "fallback_voice_ids": ["cartesia-Cimo", "minimax-Cimo"],
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "echo_verification": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "nato_phonetic_alphabet": {"custom_prompt": "custom_prompt"},
                        "natural_filler_words": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                        "smart_matching": {"custom_prompt": "custom_prompt"},
                        "speech_normalization": {"custom_prompt": "custom_prompt"},
                    },
                    "interruption_sensitivity": 1,
                    "ivr_option": {
                        "action": {"type": "hangup"},
                        "detection_prompt": "detection_prompt",
                    },
                    "language": "en-US",
                    "max_call_duration_ms": 3600000,
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_call_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_call_analysis_model": "gpt-4.1-mini",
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
                    "pronunciation_dictionary": [
                        {
                            "alphabet": "ipa",
                            "phoneme": "ˈæktʃuəli",
                            "word": "actually",
                        }
                    ],
                    "reminder_max_count": 2,
                    "reminder_trigger_ms": 10000,
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "responsiveness": 1,
                    "ring_duration_ms": 30000,
                    "signed_url_expiration_ms": 86400000,
                    "stt_mode": "fast",
                    "timezone": "America/New_York",
                    "user_dtmf_options": {
                        "digit_limit": 1,
                        "termination_key": "#",
                        "timeout_ms": 1000,
                    },
                    "version_description": "Customer support agent for handling product inquiries",
                    "version_title": "Production hotfix",
                    "vocab_specialization": "general",
                    "voice_id": "retell-Cimo",
                    "voice_model": "eleven_flash_v2",
                    "voice_speed": 1,
                    "voice_temperature": 1,
                    "voicemail_option": {
                        "action": {
                            "text": "Please give us a callback tomorrow at 10am.",
                            "type": "static_text",
                        },
                        "detection_prompt": "detection_prompt",
                    },
                    "volume": 1,
                    "webhook_events": ["call_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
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
                    "start_speaker": "agent",
                },
                "retell_llm": {
                    "allow_begin_message_interruption": False,
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "begin_message": "Hey I am a virtual assistant calling from Retell Hospital.",
                    "general_tools": [
                        {
                            "name": "end_call",
                            "type": "end_call",
                            "custom_sip_headers": {"foo": "string"},
                            "description": "End the call with user.",
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "speak_during_execution": True,
                        }
                    ],
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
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
                    "start_speaker": "user",
                },
            },
            agent_version="latest_published",
            direction="inbound",
            from_number="+14157774444",
            metadata={},
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
            to_number="+12137774445",
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_register_phone_call(self, client: Retell) -> None:
        response = client.call.with_raw_response.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_register_phone_call(self, client: Retell) -> None:
        with client.call.with_streaming_response.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(PhoneCallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_rerun_analysis(self, client: Retell) -> None:
        call = client.call.rerun_analysis(
            "call_119c3f8e47135a29e65947eeb34cf12d",
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_rerun_analysis(self, client: Retell) -> None:
        response = client.call.with_raw_response.rerun_analysis(
            "call_119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_rerun_analysis(self, client: Retell) -> None:
        with client.call.with_streaming_response.rerun_analysis(
            "call_119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_rerun_analysis(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.rerun_analysis(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop(self, client: Retell) -> None:
        call = client.call.stop(
            "call_a4441234567890777c4a4a123e6",
        )
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop(self, client: Retell) -> None:
        response = client.call.with_raw_response.stop(
            "call_a4441234567890777c4a4a123e6",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop(self, client: Retell) -> None:
        with client.call.with_streaming_response.stop(
            "call_a4441234567890777c4a4a123e6",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert call is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.stop(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_take_over_live(self, client: Retell) -> None:
        call = client.call.take_over_live(
            call_id="119c3f8e47135a29e65947eeb34cf12d",
            participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
        )
        assert_matches_type(CallTakeOverLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_take_over_live(self, client: Retell) -> None:
        response = client.call.with_raw_response.take_over_live(
            call_id="119c3f8e47135a29e65947eeb34cf12d",
            participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallTakeOverLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_take_over_live(self, client: Retell) -> None:
        with client.call.with_streaming_response.take_over_live(
            call_id="119c3f8e47135a29e65947eeb34cf12d",
            participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallTakeOverLiveResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_take_over_live(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.take_over_live(
                call_id="",
                participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_live(self, client: Retell) -> None:
        call = client.call.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
        )
        assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_live_with_all_params(self, client: Retell) -> None:
        call = client.call.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
            call_control={
                "additional_context": "Customer just opened a support ticket about billing.",
                "trigger_response": True,
            },
            fields_to_override={
                "data_storage_setting": "everything_except_pii",
                "metadata": {
                    "customer_id": "cust_123",
                    "notes": "Follow-up required",
                },
                "override_dynamic_variables": {"additional_discount": "15%"},
            },
        )
        assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_live(self, client: Retell) -> None:
        response = client.call.with_raw_response.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_live(self, client: Retell) -> None:
        with client.call.with_streaming_response.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_live(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            client.call.with_raw_response.update_live(
                call_id="",
            )


class TestAsyncCall:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.retrieve(
            "119c3f8e47135a29e65947eeb34cf12d",
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.retrieve(
            "119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.retrieve(
            "119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.update(
            call_id="call_a4441234567890777c4a4a123e6",
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.update(
            call_id="call_a4441234567890777c4a4a123e6",
            custom_attributes={
                "custom_attribute_1": "value1",
                "custom_attribute_2": "value2",
            },
            data_storage_setting="everything_except_pii",
            metadata={
                "customer_id": "cust_123",
                "notes": "Follow-up required",
            },
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.update(
            call_id="call_a4441234567890777c4a4a123e6",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.update(
            call_id="call_a4441234567890777c4a4a123e6",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.update(
                call_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.list()
        assert_matches_type(CallListResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.list(
            filter_criteria={
                "agent": [
                    {
                        "agent_id": "x",
                        "version": [0],
                    }
                ],
                "agent_tag": {
                    "op": "in",
                    "type": "enum",
                    "value": ["string"],
                },
                "batch_call_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "call_id": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "call_status": {
                    "op": "in",
                    "type": "enum",
                    "value": ["not_connected"],
                },
                "call_successful": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "call_type": {
                    "op": "in",
                    "type": "enum",
                    "value": ["web_call"],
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
                "dynamic_variables": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "e2e_latency_p50": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "end_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "from_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "in_voicemail": {
                    "op": "eq",
                    "type": "boolean",
                    "value": True,
                },
                "metadata": [
                    {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                        "key": "key",
                    }
                ],
                "start_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "to_number": {
                    "op": "eq",
                    "type": "string",
                    "value": "value",
                },
                "tool_calls": [
                    {
                        "latency_ms": {
                            "op": "eq",
                            "type": "number",
                            "value": 0,
                        },
                        "name": "name",
                        "success": {
                            "op": "eq",
                            "type": "boolean",
                            "value": True,
                        },
                        "type": "type",
                    }
                ],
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
        assert_matches_type(CallListResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallListResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallListResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.delete(
            "119c3f8e47135a29e65947eeb34cf12d",
        )
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.delete(
            "119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.delete(
            "119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert call is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_phone_call(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_phone_call_with_all_params(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "allow_dtmf_interruption": False,
                    "allow_user_dtmf": True,
                    "ambient_sound": "coffee-shop",
                    "ambient_sound_volume": 1,
                    "backchannel_frequency": 0.9,
                    "backchannel_words": ["yeah", "uh-huh"],
                    "begin_message_delay_ms": 1000,
                    "boosted_keywords": ["retell", "kroger"],
                    "call_screening_option": {
                        "agent_identity": "Acme Health scheduling team",
                        "call_purpose": "confirming your appointment for tomorrow",
                    },
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "custom_ambient_sound_asset_id": "asset_abc123def456",
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "denoising_enhancement_level": 0.8,
                    "denoising_mode": "noise-cancellation",
                    "enable_backchannel": True,
                    "enable_colloquial_model": True,
                    "enable_dnc_detection": False,
                    "enable_dynamic_responsiveness": True,
                    "enable_dynamic_voice_speed": True,
                    "enable_expressive_mode": True,
                    "end_call_after_silence_ms": 600000,
                    "expressive_emotion_tags": ["empathetic", "excited", "sigh", "clear throat", "emphasis"],
                    "expressive_mode_prompt": "Use [sigh] for thoughtful pauses and [excited] for good news.",
                    "fallback_voice_ids": ["cartesia-Cimo", "minimax-Cimo"],
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "echo_verification": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "nato_phonetic_alphabet": {"custom_prompt": "custom_prompt"},
                        "natural_filler_words": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                        "smart_matching": {"custom_prompt": "custom_prompt"},
                        "speech_normalization": {"custom_prompt": "custom_prompt"},
                    },
                    "interruption_sensitivity": 1,
                    "ivr_option": {
                        "action": {"type": "hangup"},
                        "detection_prompt": "detection_prompt",
                    },
                    "language": "en-US",
                    "max_call_duration_ms": 3600000,
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_call_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_call_analysis_model": "gpt-4.1-mini",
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
                    "pronunciation_dictionary": [
                        {
                            "alphabet": "ipa",
                            "phoneme": "ˈæktʃuəli",
                            "word": "actually",
                        }
                    ],
                    "reminder_max_count": 2,
                    "reminder_trigger_ms": 10000,
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "responsiveness": 1,
                    "ring_duration_ms": 30000,
                    "signed_url_expiration_ms": 86400000,
                    "stt_mode": "fast",
                    "timezone": "America/New_York",
                    "user_dtmf_options": {
                        "digit_limit": 1,
                        "termination_key": "#",
                        "timeout_ms": 1000,
                    },
                    "version_description": "Customer support agent for handling product inquiries",
                    "version_title": "Production hotfix",
                    "vocab_specialization": "general",
                    "voice_id": "retell-Cimo",
                    "voice_model": "eleven_flash_v2",
                    "voice_speed": 1,
                    "voice_temperature": 1,
                    "voicemail_option": {
                        "action": {
                            "text": "Please give us a callback tomorrow at 10am.",
                            "type": "static_text",
                        },
                        "detection_prompt": "detection_prompt",
                    },
                    "volume": 1,
                    "webhook_events": ["call_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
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
                    "start_speaker": "agent",
                },
                "retell_llm": {
                    "allow_begin_message_interruption": False,
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "begin_message": "Hey I am a virtual assistant calling from Retell Hospital.",
                    "general_tools": [
                        {
                            "name": "end_call",
                            "type": "end_call",
                            "custom_sip_headers": {"foo": "string"},
                            "description": "End the call with user.",
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "speak_during_execution": True,
                        }
                    ],
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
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
                    "start_speaker": "user",
                },
            },
            custom_sip_headers={"X-Custom-Header": "Custom Value"},
            honor_internal_dnc=True,
            idempotency_key="idempotency_key",
            ignore_e164_validation=True,
            metadata={},
            override_agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            override_agent_version="latest_published",
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_phone_call(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_phone_call(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.create_phone_call(
            from_number="+14157774444",
            to_number="+12137774445",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(PhoneCallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_web_call(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert_matches_type(CreateWebCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_web_call_with_all_params(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "allow_dtmf_interruption": False,
                    "allow_user_dtmf": True,
                    "ambient_sound": "coffee-shop",
                    "ambient_sound_volume": 1,
                    "backchannel_frequency": 0.9,
                    "backchannel_words": ["yeah", "uh-huh"],
                    "begin_message_delay_ms": 1000,
                    "boosted_keywords": ["retell", "kroger"],
                    "call_screening_option": {
                        "agent_identity": "Acme Health scheduling team",
                        "call_purpose": "confirming your appointment for tomorrow",
                    },
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "custom_ambient_sound_asset_id": "asset_abc123def456",
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "denoising_enhancement_level": 0.8,
                    "denoising_mode": "noise-cancellation",
                    "enable_backchannel": True,
                    "enable_colloquial_model": True,
                    "enable_dnc_detection": False,
                    "enable_dynamic_responsiveness": True,
                    "enable_dynamic_voice_speed": True,
                    "enable_expressive_mode": True,
                    "end_call_after_silence_ms": 600000,
                    "expressive_emotion_tags": ["empathetic", "excited", "sigh", "clear throat", "emphasis"],
                    "expressive_mode_prompt": "Use [sigh] for thoughtful pauses and [excited] for good news.",
                    "fallback_voice_ids": ["cartesia-Cimo", "minimax-Cimo"],
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "echo_verification": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "nato_phonetic_alphabet": {"custom_prompt": "custom_prompt"},
                        "natural_filler_words": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                        "smart_matching": {"custom_prompt": "custom_prompt"},
                        "speech_normalization": {"custom_prompt": "custom_prompt"},
                    },
                    "interruption_sensitivity": 1,
                    "ivr_option": {
                        "action": {"type": "hangup"},
                        "detection_prompt": "detection_prompt",
                    },
                    "language": "en-US",
                    "max_call_duration_ms": 3600000,
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_call_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_call_analysis_model": "gpt-4.1-mini",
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
                    "pronunciation_dictionary": [
                        {
                            "alphabet": "ipa",
                            "phoneme": "ˈæktʃuəli",
                            "word": "actually",
                        }
                    ],
                    "reminder_max_count": 2,
                    "reminder_trigger_ms": 10000,
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "responsiveness": 1,
                    "ring_duration_ms": 30000,
                    "signed_url_expiration_ms": 86400000,
                    "stt_mode": "fast",
                    "timezone": "America/New_York",
                    "user_dtmf_options": {
                        "digit_limit": 1,
                        "termination_key": "#",
                        "timeout_ms": 1000,
                    },
                    "version_description": "Customer support agent for handling product inquiries",
                    "version_title": "Production hotfix",
                    "vocab_specialization": "general",
                    "voice_id": "retell-Cimo",
                    "voice_model": "eleven_flash_v2",
                    "voice_speed": 1,
                    "voice_temperature": 1,
                    "voicemail_option": {
                        "action": {
                            "text": "Please give us a callback tomorrow at 10am.",
                            "type": "static_text",
                        },
                        "detection_prompt": "detection_prompt",
                    },
                    "volume": 1,
                    "webhook_events": ["call_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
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
                    "start_speaker": "agent",
                },
                "retell_llm": {
                    "allow_begin_message_interruption": False,
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "begin_message": "Hey I am a virtual assistant calling from Retell Hospital.",
                    "general_tools": [
                        {
                            "name": "end_call",
                            "type": "end_call",
                            "custom_sip_headers": {"foo": "string"},
                            "description": "End the call with user.",
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "speak_during_execution": True,
                        }
                    ],
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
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
                    "start_speaker": "user",
                },
            },
            agent_version="latest_published",
            current_node_id="collect_info",
            current_state="information_collection",
            metadata={},
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
        )
        assert_matches_type(CreateWebCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_web_call(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CreateWebCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_web_call(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.create_web_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CreateWebCallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_listen_live(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.listen_live(
            "119c3f8e47135a29e65947eeb34cf12d",
        )
        assert_matches_type(CallListenLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_listen_live(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.listen_live(
            "119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallListenLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_listen_live(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.listen_live(
            "119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallListenLiveResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_listen_live(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.listen_live(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_register_phone_call(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_register_phone_call_with_all_params(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
            agent_override={
                "agent": {
                    "agent_name": "Jarvis",
                    "allow_dtmf_interruption": False,
                    "allow_user_dtmf": True,
                    "ambient_sound": "coffee-shop",
                    "ambient_sound_volume": 1,
                    "backchannel_frequency": 0.9,
                    "backchannel_words": ["yeah", "uh-huh"],
                    "begin_message_delay_ms": 1000,
                    "boosted_keywords": ["retell", "kroger"],
                    "call_screening_option": {
                        "agent_identity": "Acme Health scheduling team",
                        "call_purpose": "confirming your appointment for tomorrow",
                    },
                    "contact_memory_config": {
                        "enable_read": True,
                        "enable_update": True,
                    },
                    "custom_ambient_sound_asset_id": "asset_abc123def456",
                    "custom_stt_config": {
                        "endpointing_ms": 0,
                        "provider": "azure",
                        "model": "nova-3",
                    },
                    "data_storage_retention_days": 30,
                    "data_storage_setting": "everything",
                    "denoising_enhancement_level": 0.8,
                    "denoising_mode": "noise-cancellation",
                    "enable_backchannel": True,
                    "enable_colloquial_model": True,
                    "enable_dnc_detection": False,
                    "enable_dynamic_responsiveness": True,
                    "enable_dynamic_voice_speed": True,
                    "enable_expressive_mode": True,
                    "end_call_after_silence_ms": 600000,
                    "expressive_emotion_tags": ["empathetic", "excited", "sigh", "clear throat", "emphasis"],
                    "expressive_mode_prompt": "Use [sigh] for thoughtful pauses and [excited] for good news.",
                    "fallback_voice_ids": ["cartesia-Cimo", "minimax-Cimo"],
                    "guardrail_config": {
                        "input_topics": ["platform_integrity_jailbreaking"],
                        "output_topics": ["harassment"],
                    },
                    "handbook_config": {
                        "ai_disclosure": {"custom_prompt": "custom_prompt"},
                        "conversational": {"custom_prompt": "custom_prompt"},
                        "customer_support": {"custom_prompt": "custom_prompt"},
                        "echo_verification": {"custom_prompt": "custom_prompt"},
                        "high_empathy": {"custom_prompt": "custom_prompt"},
                        "nato_phonetic_alphabet": {"custom_prompt": "custom_prompt"},
                        "natural_filler_words": {"custom_prompt": "custom_prompt"},
                        "scope_boundaries": {"custom_prompt": "custom_prompt"},
                        "smart_matching": {"custom_prompt": "custom_prompt"},
                        "speech_normalization": {"custom_prompt": "custom_prompt"},
                    },
                    "interruption_sensitivity": 1,
                    "ivr_option": {
                        "action": {"type": "hangup"},
                        "detection_prompt": "detection_prompt",
                    },
                    "language": "en-US",
                    "max_call_duration_ms": 3600000,
                    "opt_in_signed_url": True,
                    "pii_config": {
                        "categories": ["person_name"],
                        "mode": "post_call",
                    },
                    "post_call_analysis_data": [
                        {
                            "description": "The name of the customer.",
                            "name": "customer_name",
                            "type": "string",
                            "conditional_prompt": "conditional_prompt",
                            "examples": ["John Doe", "Jane Smith"],
                            "required": True,
                        }
                    ],
                    "post_call_analysis_model": "gpt-4.1-mini",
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
                    "pronunciation_dictionary": [
                        {
                            "alphabet": "ipa",
                            "phoneme": "ˈæktʃuəli",
                            "word": "actually",
                        }
                    ],
                    "reminder_max_count": 2,
                    "reminder_trigger_ms": 10000,
                    "response_engine": {
                        "llm_id": "llm_234sdertfsdsfsdf",
                        "type": "retell-llm",
                        "version": 0,
                    },
                    "responsiveness": 1,
                    "ring_duration_ms": 30000,
                    "signed_url_expiration_ms": 86400000,
                    "stt_mode": "fast",
                    "timezone": "America/New_York",
                    "user_dtmf_options": {
                        "digit_limit": 1,
                        "termination_key": "#",
                        "timeout_ms": 1000,
                    },
                    "version_description": "Customer support agent for handling product inquiries",
                    "version_title": "Production hotfix",
                    "vocab_specialization": "general",
                    "voice_id": "retell-Cimo",
                    "voice_model": "eleven_flash_v2",
                    "voice_speed": 1,
                    "voice_temperature": 1,
                    "voicemail_option": {
                        "action": {
                            "text": "Please give us a callback tomorrow at 10am.",
                            "type": "static_text",
                        },
                        "detection_prompt": "detection_prompt",
                    },
                    "volume": 1,
                    "webhook_events": ["call_started"],
                    "webhook_timeout_ms": 10000,
                    "webhook_url": "https://webhook-url-here",
                },
                "conversation_flow": {
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["kb_001", "kb_002"],
                    "model_config": {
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
                    "start_speaker": "agent",
                },
                "retell_llm": {
                    "allow_begin_message_interruption": False,
                    "as_needed_kb_config": {
                        "execution_message_description": "execution_message_description",
                        "execution_message_type": "prompt",
                        "speak_during_execution": True,
                        "when_to_search": "when_to_search",
                    },
                    "as_needed_knowledge_base_ids": ["string"],
                    "begin_after_user_silence_ms": 2000,
                    "begin_message": "Hey I am a virtual assistant calling from Retell Hospital.",
                    "general_tools": [
                        {
                            "name": "end_call",
                            "type": "end_call",
                            "custom_sip_headers": {"foo": "string"},
                            "description": "End the call with user.",
                            "execution_message_description": "execution_message_description",
                            "execution_message_type": "prompt",
                            "speak_during_execution": True,
                        }
                    ],
                    "kb_config": {
                        "filter_score": 0.6,
                        "top_k": 3,
                    },
                    "knowledge_base_ids": ["string"],
                    "model_config": {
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
                    "start_speaker": "user",
                },
            },
            agent_version="latest_published",
            direction="inbound",
            from_number="+14157774444",
            metadata={},
            retell_llm_dynamic_variables={"customer_name": "John Doe"},
            to_number="+12137774445",
        )
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_register_phone_call(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(PhoneCallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_register_phone_call(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.register_phone_call(
            agent_id="oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(PhoneCallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_rerun_analysis(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.rerun_analysis(
            "call_119c3f8e47135a29e65947eeb34cf12d",
        )
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_rerun_analysis(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.rerun_analysis(
            "call_119c3f8e47135a29e65947eeb34cf12d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_rerun_analysis(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.rerun_analysis(
            "call_119c3f8e47135a29e65947eeb34cf12d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_rerun_analysis(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.rerun_analysis(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.stop(
            "call_a4441234567890777c4a4a123e6",
        )
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.stop(
            "call_a4441234567890777c4a4a123e6",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert call is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.stop(
            "call_a4441234567890777c4a4a123e6",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert call is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.stop(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_take_over_live(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.take_over_live(
            call_id="119c3f8e47135a29e65947eeb34cf12d",
            participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
        )
        assert_matches_type(CallTakeOverLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_take_over_live(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.take_over_live(
            call_id="119c3f8e47135a29e65947eeb34cf12d",
            participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallTakeOverLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_take_over_live(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.take_over_live(
            call_id="119c3f8e47135a29e65947eeb34cf12d",
            participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallTakeOverLiveResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_take_over_live(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.take_over_live(
                call_id="",
                participant_id="listener_a1b2c3d4e5f6g7h8i9j0",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_live(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
        )
        assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_live_with_all_params(self, async_client: AsyncRetell) -> None:
        call = await async_client.call.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
            call_control={
                "additional_context": "Customer just opened a support ticket about billing.",
                "trigger_response": True,
            },
            fields_to_override={
                "data_storage_setting": "everything_except_pii",
                "metadata": {
                    "customer_id": "cust_123",
                    "notes": "Follow-up required",
                },
                "override_dynamic_variables": {"additional_discount": "15%"},
            },
        )
        assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_live(self, async_client: AsyncRetell) -> None:
        response = await async_client.call.with_raw_response.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_live(self, async_client: AsyncRetell) -> None:
        async with async_client.call.with_streaming_response.update_live(
            call_id="call_a4441234567890777c4a4a123e6",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallUpdateLiveResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_live(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_id` but received ''"):
            await async_client.call.with_raw_response.update_live(
                call_id="",
            )
