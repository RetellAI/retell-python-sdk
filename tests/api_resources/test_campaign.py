# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from retell import Retell, AsyncRetell
from tests.utils import assert_matches_type
from retell.types import (
    CampaignGetResponse,
    CampaignListResponse,
    CampaignStopResponse,
    CampaignPauseResponse,
    CampaignCreateResponse,
    CampaignLaunchResponse,
    CampaignResumeResponse,
    CampaignUpdateResponse,
    CampaignValidateResponse,
    CampaignDuplicateResponse,
    CampaignPurchaseNumbersResponse,
    CampaignUploadAndLaunchResponse,
)
from retell._utils import parse_date

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCampaign:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_1(self, client: Retell) -> None:
        campaign = client.campaign.create()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: Retell) -> None:
        campaign = client.campaign.create(
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            campaign_type="one_time",
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="Q3 Solar Outbound",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            schedule_timestamp=1735718400000,
            schedule_type="now",
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_1(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_1(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_2(self, client: Retell) -> None:
        campaign = client.campaign.create(
            schedule_type="now",
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Retell) -> None:
        campaign = client.campaign.create(
            schedule_type="now",
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            campaign_type="one_time",
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="Q3 Solar Outbound",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            schedule_timestamp=1735718400000,
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_2(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.create(
            schedule_type="now",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_2(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.create(
            schedule_type="now",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_3(self, client: Retell) -> None:
        campaign = client.campaign.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_3(self, client: Retell) -> None:
        campaign = client.campaign.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            campaign_type="one_time",
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="Q3 Solar Outbound",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_3(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_3(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Retell) -> None:
        campaign = client.campaign.update(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Retell) -> None:
        campaign = client.campaign.update(
            campaign_id="campaign_id",
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="x",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.update(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.update(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.update(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Retell) -> None:
        campaign = client.campaign.list()
        assert_matches_type(CampaignListResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Retell) -> None:
        campaign = client.campaign.list(
            filter_criteria={
                "created_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "status": {
                    "op": "in",
                    "type": "enum",
                    "value": ["draft"],
                },
            },
            limit=1,
            pagination_key="pagination_key",
            search_query="search_query",
            sort_order="ascending",
        )
        assert_matches_type(CampaignListResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignListResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignListResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Retell) -> None:
        campaign = client.campaign.delete(
            "campaign_id",
        )
        assert campaign is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.delete(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert campaign is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.delete(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert campaign is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_duplicate(self, client: Retell) -> None:
        campaign = client.campaign.duplicate(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_duplicate_with_all_params(self, client: Retell) -> None:
        campaign = client.campaign.duplicate(
            campaign_id="campaign_id",
            mode="settings_only",
        )
        assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_duplicate(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.duplicate(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_duplicate(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.duplicate(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_duplicate(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.duplicate(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get(self, client: Retell) -> None:
        campaign = client.campaign.get(
            "campaign_id",
        )
        assert_matches_type(CampaignGetResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.get(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignGetResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.get(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignGetResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.get(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_launch_overload_1(self, client: Retell) -> None:
        campaign = client.campaign.launch(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_launch_with_all_params_overload_1(self, client: Retell) -> None:
        campaign = client.campaign.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
            schedule_type="now",
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_launch_overload_1(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.launch(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_launch_overload_1(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.launch(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_launch_overload_1(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.launch(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_launch_overload_2(self, client: Retell) -> None:
        campaign = client.campaign.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_launch_with_all_params_overload_2(self, client: Retell) -> None:
        campaign = client.campaign.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_launch_overload_2(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_launch_overload_2(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_launch_overload_2(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.launch(
                campaign_id="",
                schedule_timestamp=1735718400000,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_pause(self, client: Retell) -> None:
        campaign = client.campaign.pause(
            "campaign_id",
        )
        assert_matches_type(CampaignPauseResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_pause(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.pause(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignPauseResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_pause(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.pause(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignPauseResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_pause(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.pause(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_purchase_numbers(self, client: Retell) -> None:
        campaign = client.campaign.purchase_numbers(
            campaign_id="campaign_id",
            number_provider="twilio",
        )
        assert_matches_type(CampaignPurchaseNumbersResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_purchase_numbers(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.purchase_numbers(
            campaign_id="campaign_id",
            number_provider="twilio",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignPurchaseNumbersResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_purchase_numbers(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.purchase_numbers(
            campaign_id="campaign_id",
            number_provider="twilio",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignPurchaseNumbersResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_purchase_numbers(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.purchase_numbers(
                campaign_id="",
                number_provider="twilio",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_resume(self, client: Retell) -> None:
        campaign = client.campaign.resume(
            "campaign_id",
        )
        assert_matches_type(CampaignResumeResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_resume(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.resume(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignResumeResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_resume(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.resume(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignResumeResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_resume(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.resume(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop(self, client: Retell) -> None:
        campaign = client.campaign.stop(
            "campaign_id",
        )
        assert_matches_type(CampaignStopResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.stop(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignStopResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.stop(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignStopResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.stop(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upload_and_launch(self, client: Retell) -> None:
        campaign = client.campaign.upload_and_launch(
            campaign={},
            file=b"Example data",
        )
        assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_upload_and_launch_with_all_params(self, client: Retell) -> None:
        campaign = client.campaign.upload_and_launch(
            campaign={
                "campaign_contact_validation_config": {
                    "additional_dedup": ["J!Q0Ok0bzJb7"],
                    "dnc": {
                        "federal": True,
                        "states": True,
                    },
                    "internal_dnc": True,
                    "line_type": {
                        "filter_landline": True,
                        "filter_voip": True,
                    },
                    "rnd": {"consent_age_days": 0},
                    "tcpa": True,
                },
                "column_mapping": [
                    {
                        "external_field_name": "external_field_name",
                        "field_name": "field_name",
                    }
                ],
                "default_country": "se",
                "name": "Q3 Solar Outbound",
                "number_config": {
                    "max_concurrency": 1,
                    "max_cps_by_provider": {"retell-twilio": 5},
                    "number_auto_fill_config": {
                        "ca": {
                            "regular": 1,
                            "toll_free": 1,
                        },
                        "us": {
                            "regular": 2,
                            "toll_free": 1,
                        },
                    },
                    "number_pool": {
                        "foo": {
                            "coverage": [
                                {
                                    "area_codes": ["415", "650"],
                                    "country": "US",
                                }
                            ],
                            "others": True,
                        }
                    },
                    "number_rotation_mode": "round_robin",
                },
                "schedule_timestamp": 1735718400000,
                "schedule_type": "now",
                "sequence": {
                    "contact_window": {
                        "exclude_holiday_dates": {
                            "dates": [parse_date("2019-12-27")],
                            "type": "static",
                        },
                        "rules": [
                            {
                                "day": "Monday",
                                "end": 1,
                                "start": 0,
                            }
                        ],
                    },
                    "enable_callback": True,
                    "enable_double_dial": True,
                    "fallback_timezone": "fallback_timezone",
                    "global_outcomes": [
                        {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        }
                    ],
                    "nodes": {
                        "foo": {
                            "attempts": [
                                {
                                    "delay_ms": 0,
                                    "voicemail_override": {
                                        "action": {
                                            "text": "Summarize the call in 2 sentences.",
                                            "type": "prompt",
                                        },
                                        "detection_prompt": "detection_prompt",
                                    },
                                }
                            ],
                            "campaign_sequence_node_id": "campaign_sequence_node_id",
                            "else_outcome": {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            },
                            "name": "name",
                            "node_type": "phone_call",
                            "outcomes": [
                                {
                                    "destination_node_id": "destination_node_id",
                                    "name": "name",
                                    "outcome_id": "outcome_id",
                                    "transition_condition": {
                                        "prompt": "prompt",
                                        "type": "prompt",
                                    },
                                    "contact_field_mapping": [
                                        {
                                            "contact_field_name": "contact_field_name",
                                            "value": "string",
                                        }
                                    ],
                                    "delay_ms": 0,
                                }
                            ],
                            "inbound_agent": {
                                "agent_id": "agent_id",
                                "type": "const",
                                "version": "string",
                            },
                            "outbound_agent": {
                                "agent_id": "agent_id",
                                "type": "const",
                                "version": "string",
                            },
                        }
                    },
                    "start_node_id": "start_node_id",
                    "timezone_source": {"type": "auto_detect"},
                },
            },
            file=b"Example data",
        )
        assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_upload_and_launch(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.upload_and_launch(
            campaign={},
            file=b"Example data",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_upload_and_launch(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.upload_and_launch(
            campaign={},
            file=b"Example data",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate(self, client: Retell) -> None:
        campaign = client.campaign.validate(
            "campaign_id",
        )
        assert_matches_type(CampaignValidateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate(self, client: Retell) -> None:
        response = client.campaign.with_raw_response.validate(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = response.parse()
        assert_matches_type(CampaignValidateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate(self, client: Retell) -> None:
        with client.campaign.with_streaming_response.validate(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = response.parse()
            assert_matches_type(CampaignValidateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_validate(self, client: Retell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            client.campaign.with_raw_response.validate(
                "",
            )


class TestAsyncCampaign:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.create()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.create(
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            campaign_type="one_time",
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="Q3 Solar Outbound",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            schedule_timestamp=1735718400000,
            schedule_type="now",
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.create(
            schedule_type="now",
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.create(
            schedule_type="now",
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            campaign_type="one_time",
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="Q3 Solar Outbound",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            schedule_timestamp=1735718400000,
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.create(
            schedule_type="now",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.create(
            schedule_type="now",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_3(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_3(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            campaign_type="one_time",
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="Q3 Solar Outbound",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_3(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_3(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.create(
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignCreateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.update(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.update(
            campaign_id="campaign_id",
            campaign_contact_validation_config={
                "additional_dedup": ["J!Q0Ok0bzJb7"],
                "dnc": {
                    "federal": True,
                    "states": True,
                },
                "internal_dnc": True,
                "line_type": {
                    "filter_landline": True,
                    "filter_voip": True,
                },
                "rnd": {"consent_age_days": 0},
                "tcpa": True,
            },
            contact_source={
                "enrollment_filter": {
                    "contact_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "contact_tag_ids": {
                        "op": "in",
                        "type": "enum",
                        "value": ["string"],
                    },
                    "custom_fields": [
                        {
                            "op": "eq",
                            "type": "string",
                            "value": "value",
                            "key": "key",
                        }
                    ],
                    "do_not_call": {
                        "op": "eq",
                        "type": "boolean",
                        "value": True,
                    },
                    "external_id": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                    "last_conversation_timestamp": {
                        "op": "eq",
                        "type": "number",
                        "value": 0,
                    },
                    "phone_number": {
                        "op": "eq",
                        "type": "string",
                        "value": "value",
                    },
                },
                "type": "contact",
                "exclusion_filter": {
                    "campaign": [
                        {
                            "campaign_id": "x",
                            "connected": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                            "contacted": {
                                "op": "eq",
                                "type": "boolean",
                                "value": True,
                            },
                        }
                    ],
                    "contact_id": {
                        "op": "in",
                        "type": "enum",
                        "value": {},
                    },
                },
            },
            draft_step="contacts",
            name="x",
            number_config={
                "max_concurrency": 1,
                "max_cps_by_provider": {"retell-twilio": 5},
                "number_auto_fill_config": {
                    "ca": {
                        "regular": 1,
                        "toll_free": 1,
                    },
                    "us": {
                        "regular": 2,
                        "toll_free": 1,
                    },
                },
                "number_pool": {
                    "foo": {
                        "coverage": [
                            {
                                "area_codes": ["415", "650"],
                                "country": "US",
                            }
                        ],
                        "others": True,
                    }
                },
                "number_rotation_mode": "round_robin",
            },
            sequence={
                "contact_window": {
                    "exclude_holiday_dates": {
                        "dates": [parse_date("2019-12-27")],
                        "type": "static",
                    },
                    "rules": [
                        {
                            "day": "Monday",
                            "end": 1,
                            "start": 0,
                        }
                    ],
                },
                "enable_callback": True,
                "enable_double_dial": True,
                "fallback_timezone": "fallback_timezone",
                "global_outcomes": [
                    {
                        "destination_node_id": "destination_node_id",
                        "name": "name",
                        "outcome_id": "outcome_id",
                        "transition_condition": {
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                        "contact_field_mapping": [
                            {
                                "contact_field_name": "contact_field_name",
                                "value": "string",
                            }
                        ],
                        "delay_ms": 0,
                    }
                ],
                "nodes": {
                    "foo": {
                        "attempts": [
                            {
                                "delay_ms": 0,
                                "voicemail_override": {
                                    "action": {
                                        "text": "Summarize the call in 2 sentences.",
                                        "type": "prompt",
                                    },
                                    "detection_prompt": "detection_prompt",
                                },
                            }
                        ],
                        "campaign_sequence_node_id": "campaign_sequence_node_id",
                        "else_outcome": {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        },
                        "name": "name",
                        "node_type": "phone_call",
                        "outcomes": [
                            {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            }
                        ],
                        "inbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                        "outbound_agent": {
                            "agent_id": "agent_id",
                            "type": "const",
                            "version": "string",
                        },
                    }
                },
                "start_node_id": "start_node_id",
                "timezone_source": {"type": "auto_detect"},
            },
        )
        assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.update(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.update(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignUpdateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.update(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.list()
        assert_matches_type(CampaignListResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.list(
            filter_criteria={
                "created_timestamp": {
                    "op": "eq",
                    "type": "number",
                    "value": 0,
                },
                "status": {
                    "op": "in",
                    "type": "enum",
                    "value": ["draft"],
                },
            },
            limit=1,
            pagination_key="pagination_key",
            search_query="search_query",
            sort_order="ascending",
        )
        assert_matches_type(CampaignListResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignListResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignListResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.delete(
            "campaign_id",
        )
        assert campaign is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.delete(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert campaign is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.delete(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert campaign is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_duplicate(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.duplicate(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_duplicate_with_all_params(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.duplicate(
            campaign_id="campaign_id",
            mode="settings_only",
        )
        assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_duplicate(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.duplicate(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_duplicate(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.duplicate(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignDuplicateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_duplicate(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.duplicate(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.get(
            "campaign_id",
        )
        assert_matches_type(CampaignGetResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.get(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignGetResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.get(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignGetResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.get(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_launch_overload_1(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.launch(
            campaign_id="campaign_id",
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_launch_with_all_params_overload_1(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
            schedule_type="now",
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_launch_overload_1(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.launch(
            campaign_id="campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_launch_overload_1(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.launch(
            campaign_id="campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_launch_overload_1(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.launch(
                campaign_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_launch_overload_2(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_launch_with_all_params_overload_2(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
            schedule_type="scheduled",
        )
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_launch_overload_2(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_launch_overload_2(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.launch(
            campaign_id="campaign_id",
            schedule_timestamp=1735718400000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignLaunchResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_launch_overload_2(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.launch(
                campaign_id="",
                schedule_timestamp=1735718400000,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_pause(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.pause(
            "campaign_id",
        )
        assert_matches_type(CampaignPauseResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_pause(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.pause(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignPauseResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_pause(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.pause(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignPauseResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_pause(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.pause(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_purchase_numbers(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.purchase_numbers(
            campaign_id="campaign_id",
            number_provider="twilio",
        )
        assert_matches_type(CampaignPurchaseNumbersResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_purchase_numbers(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.purchase_numbers(
            campaign_id="campaign_id",
            number_provider="twilio",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignPurchaseNumbersResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_purchase_numbers(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.purchase_numbers(
            campaign_id="campaign_id",
            number_provider="twilio",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignPurchaseNumbersResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_purchase_numbers(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.purchase_numbers(
                campaign_id="",
                number_provider="twilio",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_resume(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.resume(
            "campaign_id",
        )
        assert_matches_type(CampaignResumeResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_resume(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.resume(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignResumeResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_resume(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.resume(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignResumeResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_resume(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.resume(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.stop(
            "campaign_id",
        )
        assert_matches_type(CampaignStopResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.stop(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignStopResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.stop(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignStopResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.stop(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upload_and_launch(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.upload_and_launch(
            campaign={},
            file=b"Example data",
        )
        assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_upload_and_launch_with_all_params(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.upload_and_launch(
            campaign={
                "campaign_contact_validation_config": {
                    "additional_dedup": ["J!Q0Ok0bzJb7"],
                    "dnc": {
                        "federal": True,
                        "states": True,
                    },
                    "internal_dnc": True,
                    "line_type": {
                        "filter_landline": True,
                        "filter_voip": True,
                    },
                    "rnd": {"consent_age_days": 0},
                    "tcpa": True,
                },
                "column_mapping": [
                    {
                        "external_field_name": "external_field_name",
                        "field_name": "field_name",
                    }
                ],
                "default_country": "se",
                "name": "Q3 Solar Outbound",
                "number_config": {
                    "max_concurrency": 1,
                    "max_cps_by_provider": {"retell-twilio": 5},
                    "number_auto_fill_config": {
                        "ca": {
                            "regular": 1,
                            "toll_free": 1,
                        },
                        "us": {
                            "regular": 2,
                            "toll_free": 1,
                        },
                    },
                    "number_pool": {
                        "foo": {
                            "coverage": [
                                {
                                    "area_codes": ["415", "650"],
                                    "country": "US",
                                }
                            ],
                            "others": True,
                        }
                    },
                    "number_rotation_mode": "round_robin",
                },
                "schedule_timestamp": 1735718400000,
                "schedule_type": "now",
                "sequence": {
                    "contact_window": {
                        "exclude_holiday_dates": {
                            "dates": [parse_date("2019-12-27")],
                            "type": "static",
                        },
                        "rules": [
                            {
                                "day": "Monday",
                                "end": 1,
                                "start": 0,
                            }
                        ],
                    },
                    "enable_callback": True,
                    "enable_double_dial": True,
                    "fallback_timezone": "fallback_timezone",
                    "global_outcomes": [
                        {
                            "destination_node_id": "destination_node_id",
                            "name": "name",
                            "outcome_id": "outcome_id",
                            "transition_condition": {
                                "prompt": "prompt",
                                "type": "prompt",
                            },
                            "contact_field_mapping": [
                                {
                                    "contact_field_name": "contact_field_name",
                                    "value": "string",
                                }
                            ],
                            "delay_ms": 0,
                        }
                    ],
                    "nodes": {
                        "foo": {
                            "attempts": [
                                {
                                    "delay_ms": 0,
                                    "voicemail_override": {
                                        "action": {
                                            "text": "Summarize the call in 2 sentences.",
                                            "type": "prompt",
                                        },
                                        "detection_prompt": "detection_prompt",
                                    },
                                }
                            ],
                            "campaign_sequence_node_id": "campaign_sequence_node_id",
                            "else_outcome": {
                                "destination_node_id": "destination_node_id",
                                "name": "name",
                                "outcome_id": "outcome_id",
                                "transition_condition": {
                                    "prompt": "prompt",
                                    "type": "prompt",
                                },
                                "contact_field_mapping": [
                                    {
                                        "contact_field_name": "contact_field_name",
                                        "value": "string",
                                    }
                                ],
                                "delay_ms": 0,
                            },
                            "name": "name",
                            "node_type": "phone_call",
                            "outcomes": [
                                {
                                    "destination_node_id": "destination_node_id",
                                    "name": "name",
                                    "outcome_id": "outcome_id",
                                    "transition_condition": {
                                        "prompt": "prompt",
                                        "type": "prompt",
                                    },
                                    "contact_field_mapping": [
                                        {
                                            "contact_field_name": "contact_field_name",
                                            "value": "string",
                                        }
                                    ],
                                    "delay_ms": 0,
                                }
                            ],
                            "inbound_agent": {
                                "agent_id": "agent_id",
                                "type": "const",
                                "version": "string",
                            },
                            "outbound_agent": {
                                "agent_id": "agent_id",
                                "type": "const",
                                "version": "string",
                            },
                        }
                    },
                    "start_node_id": "start_node_id",
                    "timezone_source": {"type": "auto_detect"},
                },
            },
            file=b"Example data",
        )
        assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_upload_and_launch(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.upload_and_launch(
            campaign={},
            file=b"Example data",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_upload_and_launch(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.upload_and_launch(
            campaign={},
            file=b"Example data",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignUploadAndLaunchResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate(self, async_client: AsyncRetell) -> None:
        campaign = await async_client.campaign.validate(
            "campaign_id",
        )
        assert_matches_type(CampaignValidateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate(self, async_client: AsyncRetell) -> None:
        response = await async_client.campaign.with_raw_response.validate(
            "campaign_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        campaign = await response.parse()
        assert_matches_type(CampaignValidateResponse, campaign, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate(self, async_client: AsyncRetell) -> None:
        async with async_client.campaign.with_streaming_response.validate(
            "campaign_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            campaign = await response.parse()
            assert_matches_type(CampaignValidateResponse, campaign, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_validate(self, async_client: AsyncRetell) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `campaign_id` but received ''"):
            await async_client.campaign.with_raw_response.validate(
                "",
            )
