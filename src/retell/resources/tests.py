# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable
from typing_extensions import Literal

import httpx

from ..types import (
    test_list_test_runs_params,
    test_list_batch_tests_params,
    test_create_batch_test_params,
    test_list_test_case_definitions_params,
    test_create_test_case_definition_params,
    test_update_test_case_definition_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.batch_test_response import BatchTestResponse
from ..types.test_case_job_response import TestCaseJobResponse
from ..types.test_list_test_runs_response import TestListTestRunsResponse
from ..types.test_case_definition_response import TestCaseDefinitionResponse
from ..types.test_list_batch_tests_response import TestListBatchTestsResponse
from ..types.test_list_test_case_definitions_response import TestListTestCaseDefinitionsResponse

__all__ = ["TestsResource", "AsyncTestsResource"]


class TestsResource(SyncAPIResource):
    __test__ = False

    @cached_property
    def with_raw_response(self) -> TestsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return TestsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TestsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return TestsResourceWithStreamingResponse(self)

    def create_batch_test(
        self,
        *,
        response_engine: test_create_batch_test_params.ResponseEngine,
        test_case_definition_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> BatchTestResponse:
        """
        Create a batch test that runs test case definitions from
        create-test-case-definition against a Retell LLM or conversation flow version
        that an agent uses, as in that agent's `response_engine`. Poll get-batch-test
        for its status and read each run with list-test-runs.

        Args:
          response_engine: Response engine to use for the test cases. Custom LLM is not supported.

          test_case_definition_ids: Array of test case definition IDs to run

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/create-batch-test",
            body=maybe_transform(
                {
                    "response_engine": response_engine,
                    "test_case_definition_ids": test_case_definition_ids,
                },
                test_create_batch_test_params.TestCreateBatchTestParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=BatchTestResponse,
        )

    def create_test_case_definition(
        self,
        *,
        metrics: SequenceNotStr[str],
        name: str,
        response_engine: test_create_test_case_definition_params.ResponseEngine,
        user_prompt: str,
        dynamic_variables: Dict[str, str] | Omit = omit,
        llm_model: Literal[
            "gpt-4.1",
            "gpt-4.1-mini",
            "gpt-5",
            "gpt-5-mini",
            "gpt-5-nano",
            "gpt-5.1",
            "gpt-5.2",
            "gpt-5.4",
            "gpt-5.4-mini",
            "gpt-5.4-nano",
            "gpt-5.5",
            "gpt-5.6-terra",
            "gpt-5.6-luna",
            "gpt-6.3-astra",
            "gpt-6.2-astra",
            "gpt-6.2-sol",
            "gpt-6-astra",
            "gpt-6-sol",
            "gpt-6.1-sol",
            "gpt-6.1-terra",
            "gpt-6-luna",
            "tell-1",
            "claude-4.6-sonnet",
            "claude-5-opus",
            "claude-5.5-opus",
            "claude-5-sonnet",
            "claude-5.6-sonnet",
            "claude-5.5-sonnet",
            "claude-5.5-haiku",
            "claude-4.5-haiku",
            "gemini-3.0-flash",
            "gemini-3.1-flash-lite",
            "gemini-3.5-flash",
            "gemini-3.5-flash-lite",
            "gemini-3.6-flash",
            "gemini-3.7-flash",
            "gemini-3.8-flash",
            "gemini-4-neon",
            "gemini-helium",
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
        | Omit = omit,
        tool_mocks: Iterable[test_create_test_case_definition_params.ToolMock] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseDefinitionResponse:
        """
        Create a test case definition, a simulated conversation (a user prompt to play
        and metrics to evaluate) for a Retell LLM or conversation flow that an agent
        uses. Run definitions with create-batch-test.

        Args:
          metrics: Array of metric names to evaluate

          name: Name of the test case definition

          response_engine: Response engine to use for the test case. Custom LLM is not supported.

          user_prompt: User prompt to simulate in the test case

          dynamic_variables: Dynamic variables to inject into the response engine

          llm_model: LLM model to use for simulation

          tool_mocks: Mock tool calls for testing

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/create-test-case-definition",
            body=maybe_transform(
                {
                    "metrics": metrics,
                    "name": name,
                    "response_engine": response_engine,
                    "user_prompt": user_prompt,
                    "dynamic_variables": dynamic_variables,
                    "llm_model": llm_model,
                    "tool_mocks": tool_mocks,
                },
                test_create_test_case_definition_params.TestCreateTestCaseDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseDefinitionResponse,
        )

    def delete_test_case_definition(
        self,
        test_case_definition_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a test case definition

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_definition_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_definition_id` but received {test_case_definition_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/delete-test-case-definition/{test_case_definition_id}",
                test_case_definition_id=test_case_definition_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    def get_batch_test(
        self,
        test_case_batch_job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> BatchTestResponse:
        """
        Get a batch test job by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_batch_job_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_batch_job_id` but received {test_case_batch_job_id!r}"
            )
        return self._get(
            path_template("/get-batch-test/{test_case_batch_job_id}", test_case_batch_job_id=test_case_batch_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=BatchTestResponse,
        )

    def get_test_case_definition(
        self,
        test_case_definition_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseDefinitionResponse:
        """
        Get a test case definition by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_definition_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_definition_id` but received {test_case_definition_id!r}"
            )
        return self._get(
            path_template(
                "/get-test-case-definition/{test_case_definition_id}", test_case_definition_id=test_case_definition_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseDefinitionResponse,
        )

    def get_test_run(
        self,
        test_case_job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseJobResponse:
        """
        Get a test case job (test run) by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_job_id:
            raise ValueError(f"Expected a non-empty value for `test_case_job_id` but received {test_case_job_id!r}")
        return self._get(
            path_template("/get-test-run/{test_case_job_id}", test_case_job_id=test_case_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseJobResponse,
        )

    def list_batch_tests(
        self,
        *,
        type: Literal["retell-llm", "conversation-flow"],
        conversation_flow_id: str | Omit = omit,
        limit: int | Omit = omit,
        llm_id: str | Omit = omit,
        pagination_key: str | Omit = omit,
        version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestListBatchTestsResponse:
        """
        List batch test jobs with pagination

        Args:
          type: Type of response engine

          conversation_flow_id: Conversation flow ID (required when type is conversation-flow)

          limit: Maximum number of items to return.

          llm_id: LLM ID (required when type is retell-llm)

          pagination_key: Pagination key for fetching the next page.

          version: Version of the response engine (defaults to latest)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v2/list-batch-tests",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "type": type,
                        "conversation_flow_id": conversation_flow_id,
                        "limit": limit,
                        "llm_id": llm_id,
                        "pagination_key": pagination_key,
                        "version": version,
                    },
                    test_list_batch_tests_params.TestListBatchTestsParams,
                ),
            ),
            cast_to=TestListBatchTestsResponse,
        )

    def list_test_case_definitions(
        self,
        *,
        type: Literal["retell-llm", "conversation-flow"],
        conversation_flow_id: str | Omit = omit,
        limit: int | Omit = omit,
        llm_id: str | Omit = omit,
        pagination_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestListTestCaseDefinitionsResponse:
        """
        List test case definitions with pagination

        Args:
          type: Type of response engine

          conversation_flow_id: Conversation flow ID (required when type is conversation-flow)

          limit: Maximum number of items to return.

          llm_id: LLM ID (required when type is retell-llm)

          pagination_key: Pagination key for fetching the next page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v2/list-test-case-definitions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "type": type,
                        "conversation_flow_id": conversation_flow_id,
                        "limit": limit,
                        "llm_id": llm_id,
                        "pagination_key": pagination_key,
                    },
                    test_list_test_case_definitions_params.TestListTestCaseDefinitionsParams,
                ),
            ),
            cast_to=TestListTestCaseDefinitionsResponse,
        )

    def list_test_runs(
        self,
        test_case_batch_job_id: str,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestListTestRunsResponse:
        """
        List test case jobs (test runs) for a batch test job with pagination

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_batch_job_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_batch_job_id` but received {test_case_batch_job_id!r}"
            )
        return self._get(
            path_template("/v2/list-test-runs/{test_case_batch_job_id}", test_case_batch_job_id=test_case_batch_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "pagination_key": pagination_key,
                    },
                    test_list_test_runs_params.TestListTestRunsParams,
                ),
            ),
            cast_to=TestListTestRunsResponse,
        )

    def update_test_case_definition(
        self,
        test_case_definition_id: str,
        *,
        dynamic_variables: Dict[str, str] | Omit = omit,
        llm_model: Literal[
            "gpt-4.1",
            "gpt-4.1-mini",
            "gpt-5",
            "gpt-5-mini",
            "gpt-5-nano",
            "gpt-5.1",
            "gpt-5.2",
            "gpt-5.4",
            "gpt-5.4-mini",
            "gpt-5.4-nano",
            "gpt-5.5",
            "gpt-5.6-terra",
            "gpt-5.6-luna",
            "gpt-6.3-astra",
            "gpt-6.2-astra",
            "gpt-6.2-sol",
            "gpt-6-astra",
            "gpt-6-sol",
            "gpt-6.1-sol",
            "gpt-6.1-terra",
            "gpt-6-luna",
            "tell-1",
            "claude-4.6-sonnet",
            "claude-5-opus",
            "claude-5.5-opus",
            "claude-5-sonnet",
            "claude-5.6-sonnet",
            "claude-5.5-sonnet",
            "claude-5.5-haiku",
            "claude-4.5-haiku",
            "gemini-3.0-flash",
            "gemini-3.1-flash-lite",
            "gemini-3.5-flash",
            "gemini-3.5-flash-lite",
            "gemini-3.6-flash",
            "gemini-3.7-flash",
            "gemini-3.8-flash",
            "gemini-4-neon",
            "gemini-helium",
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
        | Omit = omit,
        metrics: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        response_engine: test_update_test_case_definition_params.ResponseEngine | Omit = omit,
        tool_mocks: Iterable[test_update_test_case_definition_params.ToolMock] | Omit = omit,
        user_prompt: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseDefinitionResponse:
        """
        Update a test case definition

        Args:
          dynamic_variables: Dynamic variables to inject into the response engine

          llm_model: LLM model to use for simulation

          metrics: Array of metric names to evaluate

          name: Name of the test case definition

          response_engine: Response engine to use for the test case. Custom LLM is not supported.

          tool_mocks: Mock tool calls for testing

          user_prompt: User prompt to simulate in the test case

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_definition_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_definition_id` but received {test_case_definition_id!r}"
            )
        return self._put(
            path_template(
                "/update-test-case-definition/{test_case_definition_id}",
                test_case_definition_id=test_case_definition_id,
            ),
            body=maybe_transform(
                {
                    "dynamic_variables": dynamic_variables,
                    "llm_model": llm_model,
                    "metrics": metrics,
                    "name": name,
                    "response_engine": response_engine,
                    "tool_mocks": tool_mocks,
                    "user_prompt": user_prompt,
                },
                test_update_test_case_definition_params.TestUpdateTestCaseDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseDefinitionResponse,
        )


class AsyncTestsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTestsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncTestsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTestsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncTestsResourceWithStreamingResponse(self)

    async def create_batch_test(
        self,
        *,
        response_engine: test_create_batch_test_params.ResponseEngine,
        test_case_definition_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> BatchTestResponse:
        """
        Create a batch test that runs test case definitions from
        create-test-case-definition against a Retell LLM or conversation flow version
        that an agent uses, as in that agent's `response_engine`. Poll get-batch-test
        for its status and read each run with list-test-runs.

        Args:
          response_engine: Response engine to use for the test cases. Custom LLM is not supported.

          test_case_definition_ids: Array of test case definition IDs to run

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/create-batch-test",
            body=await async_maybe_transform(
                {
                    "response_engine": response_engine,
                    "test_case_definition_ids": test_case_definition_ids,
                },
                test_create_batch_test_params.TestCreateBatchTestParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=BatchTestResponse,
        )

    async def create_test_case_definition(
        self,
        *,
        metrics: SequenceNotStr[str],
        name: str,
        response_engine: test_create_test_case_definition_params.ResponseEngine,
        user_prompt: str,
        dynamic_variables: Dict[str, str] | Omit = omit,
        llm_model: Literal[
            "gpt-4.1",
            "gpt-4.1-mini",
            "gpt-5",
            "gpt-5-mini",
            "gpt-5-nano",
            "gpt-5.1",
            "gpt-5.2",
            "gpt-5.4",
            "gpt-5.4-mini",
            "gpt-5.4-nano",
            "gpt-5.5",
            "gpt-5.6-terra",
            "gpt-5.6-luna",
            "gpt-6.3-astra",
            "gpt-6.2-astra",
            "gpt-6.2-sol",
            "gpt-6-astra",
            "gpt-6-sol",
            "gpt-6.1-sol",
            "gpt-6.1-terra",
            "gpt-6-luna",
            "tell-1",
            "claude-4.6-sonnet",
            "claude-5-opus",
            "claude-5.5-opus",
            "claude-5-sonnet",
            "claude-5.6-sonnet",
            "claude-5.5-sonnet",
            "claude-5.5-haiku",
            "claude-4.5-haiku",
            "gemini-3.0-flash",
            "gemini-3.1-flash-lite",
            "gemini-3.5-flash",
            "gemini-3.5-flash-lite",
            "gemini-3.6-flash",
            "gemini-3.7-flash",
            "gemini-3.8-flash",
            "gemini-4-neon",
            "gemini-helium",
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
        | Omit = omit,
        tool_mocks: Iterable[test_create_test_case_definition_params.ToolMock] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseDefinitionResponse:
        """
        Create a test case definition, a simulated conversation (a user prompt to play
        and metrics to evaluate) for a Retell LLM or conversation flow that an agent
        uses. Run definitions with create-batch-test.

        Args:
          metrics: Array of metric names to evaluate

          name: Name of the test case definition

          response_engine: Response engine to use for the test case. Custom LLM is not supported.

          user_prompt: User prompt to simulate in the test case

          dynamic_variables: Dynamic variables to inject into the response engine

          llm_model: LLM model to use for simulation

          tool_mocks: Mock tool calls for testing

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/create-test-case-definition",
            body=await async_maybe_transform(
                {
                    "metrics": metrics,
                    "name": name,
                    "response_engine": response_engine,
                    "user_prompt": user_prompt,
                    "dynamic_variables": dynamic_variables,
                    "llm_model": llm_model,
                    "tool_mocks": tool_mocks,
                },
                test_create_test_case_definition_params.TestCreateTestCaseDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseDefinitionResponse,
        )

    async def delete_test_case_definition(
        self,
        test_case_definition_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """
        Delete a test case definition

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_definition_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_definition_id` but received {test_case_definition_id!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/delete-test-case-definition/{test_case_definition_id}",
                test_case_definition_id=test_case_definition_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=NoneType,
        )

    async def get_batch_test(
        self,
        test_case_batch_job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> BatchTestResponse:
        """
        Get a batch test job by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_batch_job_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_batch_job_id` but received {test_case_batch_job_id!r}"
            )
        return await self._get(
            path_template("/get-batch-test/{test_case_batch_job_id}", test_case_batch_job_id=test_case_batch_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=BatchTestResponse,
        )

    async def get_test_case_definition(
        self,
        test_case_definition_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseDefinitionResponse:
        """
        Get a test case definition by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_definition_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_definition_id` but received {test_case_definition_id!r}"
            )
        return await self._get(
            path_template(
                "/get-test-case-definition/{test_case_definition_id}", test_case_definition_id=test_case_definition_id
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseDefinitionResponse,
        )

    async def get_test_run(
        self,
        test_case_job_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseJobResponse:
        """
        Get a test case job (test run) by ID

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_job_id:
            raise ValueError(f"Expected a non-empty value for `test_case_job_id` but received {test_case_job_id!r}")
        return await self._get(
            path_template("/get-test-run/{test_case_job_id}", test_case_job_id=test_case_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseJobResponse,
        )

    async def list_batch_tests(
        self,
        *,
        type: Literal["retell-llm", "conversation-flow"],
        conversation_flow_id: str | Omit = omit,
        limit: int | Omit = omit,
        llm_id: str | Omit = omit,
        pagination_key: str | Omit = omit,
        version: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestListBatchTestsResponse:
        """
        List batch test jobs with pagination

        Args:
          type: Type of response engine

          conversation_flow_id: Conversation flow ID (required when type is conversation-flow)

          limit: Maximum number of items to return.

          llm_id: LLM ID (required when type is retell-llm)

          pagination_key: Pagination key for fetching the next page.

          version: Version of the response engine (defaults to latest)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v2/list-batch-tests",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "type": type,
                        "conversation_flow_id": conversation_flow_id,
                        "limit": limit,
                        "llm_id": llm_id,
                        "pagination_key": pagination_key,
                        "version": version,
                    },
                    test_list_batch_tests_params.TestListBatchTestsParams,
                ),
            ),
            cast_to=TestListBatchTestsResponse,
        )

    async def list_test_case_definitions(
        self,
        *,
        type: Literal["retell-llm", "conversation-flow"],
        conversation_flow_id: str | Omit = omit,
        limit: int | Omit = omit,
        llm_id: str | Omit = omit,
        pagination_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestListTestCaseDefinitionsResponse:
        """
        List test case definitions with pagination

        Args:
          type: Type of response engine

          conversation_flow_id: Conversation flow ID (required when type is conversation-flow)

          limit: Maximum number of items to return.

          llm_id: LLM ID (required when type is retell-llm)

          pagination_key: Pagination key for fetching the next page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v2/list-test-case-definitions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "type": type,
                        "conversation_flow_id": conversation_flow_id,
                        "limit": limit,
                        "llm_id": llm_id,
                        "pagination_key": pagination_key,
                    },
                    test_list_test_case_definitions_params.TestListTestCaseDefinitionsParams,
                ),
            ),
            cast_to=TestListTestCaseDefinitionsResponse,
        )

    async def list_test_runs(
        self,
        test_case_batch_job_id: str,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestListTestRunsResponse:
        """
        List test case jobs (test runs) for a batch test job with pagination

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_batch_job_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_batch_job_id` but received {test_case_batch_job_id!r}"
            )
        return await self._get(
            path_template("/v2/list-test-runs/{test_case_batch_job_id}", test_case_batch_job_id=test_case_batch_job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform(
                    {
                        "limit": limit,
                        "pagination_key": pagination_key,
                    },
                    test_list_test_runs_params.TestListTestRunsParams,
                ),
            ),
            cast_to=TestListTestRunsResponse,
        )

    async def update_test_case_definition(
        self,
        test_case_definition_id: str,
        *,
        dynamic_variables: Dict[str, str] | Omit = omit,
        llm_model: Literal[
            "gpt-4.1",
            "gpt-4.1-mini",
            "gpt-5",
            "gpt-5-mini",
            "gpt-5-nano",
            "gpt-5.1",
            "gpt-5.2",
            "gpt-5.4",
            "gpt-5.4-mini",
            "gpt-5.4-nano",
            "gpt-5.5",
            "gpt-5.6-terra",
            "gpt-5.6-luna",
            "gpt-6.3-astra",
            "gpt-6.2-astra",
            "gpt-6.2-sol",
            "gpt-6-astra",
            "gpt-6-sol",
            "gpt-6.1-sol",
            "gpt-6.1-terra",
            "gpt-6-luna",
            "tell-1",
            "claude-4.6-sonnet",
            "claude-5-opus",
            "claude-5.5-opus",
            "claude-5-sonnet",
            "claude-5.6-sonnet",
            "claude-5.5-sonnet",
            "claude-5.5-haiku",
            "claude-4.5-haiku",
            "gemini-3.0-flash",
            "gemini-3.1-flash-lite",
            "gemini-3.5-flash",
            "gemini-3.5-flash-lite",
            "gemini-3.6-flash",
            "gemini-3.7-flash",
            "gemini-3.8-flash",
            "gemini-4-neon",
            "gemini-helium",
            "gemini-4-hydrogen",
            "gemini-4-carbon",
            "gemini-4-argon",
        ]
        | Omit = omit,
        metrics: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        response_engine: test_update_test_case_definition_params.ResponseEngine | Omit = omit,
        tool_mocks: Iterable[test_update_test_case_definition_params.ToolMock] | Omit = omit,
        user_prompt: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> TestCaseDefinitionResponse:
        """
        Update a test case definition

        Args:
          dynamic_variables: Dynamic variables to inject into the response engine

          llm_model: LLM model to use for simulation

          metrics: Array of metric names to evaluate

          name: Name of the test case definition

          response_engine: Response engine to use for the test case. Custom LLM is not supported.

          tool_mocks: Mock tool calls for testing

          user_prompt: User prompt to simulate in the test case

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not test_case_definition_id:
            raise ValueError(
                f"Expected a non-empty value for `test_case_definition_id` but received {test_case_definition_id!r}"
            )
        return await self._put(
            path_template(
                "/update-test-case-definition/{test_case_definition_id}",
                test_case_definition_id=test_case_definition_id,
            ),
            body=await async_maybe_transform(
                {
                    "dynamic_variables": dynamic_variables,
                    "llm_model": llm_model,
                    "metrics": metrics,
                    "name": name,
                    "response_engine": response_engine,
                    "tool_mocks": tool_mocks,
                    "user_prompt": user_prompt,
                },
                test_update_test_case_definition_params.TestUpdateTestCaseDefinitionParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=TestCaseDefinitionResponse,
        )


class TestsResourceWithRawResponse:
    __test__ = False

    def __init__(self, tests: TestsResource) -> None:
        self._tests = tests

        self.create_batch_test = to_raw_response_wrapper(
            tests.create_batch_test,
        )
        self.create_test_case_definition = to_raw_response_wrapper(
            tests.create_test_case_definition,
        )
        self.delete_test_case_definition = to_raw_response_wrapper(
            tests.delete_test_case_definition,
        )
        self.get_batch_test = to_raw_response_wrapper(
            tests.get_batch_test,
        )
        self.get_test_case_definition = to_raw_response_wrapper(
            tests.get_test_case_definition,
        )
        self.get_test_run = to_raw_response_wrapper(
            tests.get_test_run,
        )
        self.list_batch_tests = to_raw_response_wrapper(
            tests.list_batch_tests,
        )
        self.list_test_case_definitions = to_raw_response_wrapper(
            tests.list_test_case_definitions,
        )
        self.list_test_runs = to_raw_response_wrapper(
            tests.list_test_runs,
        )
        self.update_test_case_definition = to_raw_response_wrapper(
            tests.update_test_case_definition,
        )


class AsyncTestsResourceWithRawResponse:
    def __init__(self, tests: AsyncTestsResource) -> None:
        self._tests = tests

        self.create_batch_test = async_to_raw_response_wrapper(
            tests.create_batch_test,
        )
        self.create_test_case_definition = async_to_raw_response_wrapper(
            tests.create_test_case_definition,
        )
        self.delete_test_case_definition = async_to_raw_response_wrapper(
            tests.delete_test_case_definition,
        )
        self.get_batch_test = async_to_raw_response_wrapper(
            tests.get_batch_test,
        )
        self.get_test_case_definition = async_to_raw_response_wrapper(
            tests.get_test_case_definition,
        )
        self.get_test_run = async_to_raw_response_wrapper(
            tests.get_test_run,
        )
        self.list_batch_tests = async_to_raw_response_wrapper(
            tests.list_batch_tests,
        )
        self.list_test_case_definitions = async_to_raw_response_wrapper(
            tests.list_test_case_definitions,
        )
        self.list_test_runs = async_to_raw_response_wrapper(
            tests.list_test_runs,
        )
        self.update_test_case_definition = async_to_raw_response_wrapper(
            tests.update_test_case_definition,
        )


class TestsResourceWithStreamingResponse:
    __test__ = False

    def __init__(self, tests: TestsResource) -> None:
        self._tests = tests

        self.create_batch_test = to_streamed_response_wrapper(
            tests.create_batch_test,
        )
        self.create_test_case_definition = to_streamed_response_wrapper(
            tests.create_test_case_definition,
        )
        self.delete_test_case_definition = to_streamed_response_wrapper(
            tests.delete_test_case_definition,
        )
        self.get_batch_test = to_streamed_response_wrapper(
            tests.get_batch_test,
        )
        self.get_test_case_definition = to_streamed_response_wrapper(
            tests.get_test_case_definition,
        )
        self.get_test_run = to_streamed_response_wrapper(
            tests.get_test_run,
        )
        self.list_batch_tests = to_streamed_response_wrapper(
            tests.list_batch_tests,
        )
        self.list_test_case_definitions = to_streamed_response_wrapper(
            tests.list_test_case_definitions,
        )
        self.list_test_runs = to_streamed_response_wrapper(
            tests.list_test_runs,
        )
        self.update_test_case_definition = to_streamed_response_wrapper(
            tests.update_test_case_definition,
        )


class AsyncTestsResourceWithStreamingResponse:
    def __init__(self, tests: AsyncTestsResource) -> None:
        self._tests = tests

        self.create_batch_test = async_to_streamed_response_wrapper(
            tests.create_batch_test,
        )
        self.create_test_case_definition = async_to_streamed_response_wrapper(
            tests.create_test_case_definition,
        )
        self.delete_test_case_definition = async_to_streamed_response_wrapper(
            tests.delete_test_case_definition,
        )
        self.get_batch_test = async_to_streamed_response_wrapper(
            tests.get_batch_test,
        )
        self.get_test_case_definition = async_to_streamed_response_wrapper(
            tests.get_test_case_definition,
        )
        self.get_test_run = async_to_streamed_response_wrapper(
            tests.get_test_run,
        )
        self.list_batch_tests = async_to_streamed_response_wrapper(
            tests.list_batch_tests,
        )
        self.list_test_case_definitions = async_to_streamed_response_wrapper(
            tests.list_test_case_definitions,
        )
        self.list_test_runs = async_to_streamed_response_wrapper(
            tests.list_test_runs,
        )
        self.update_test_case_definition = async_to_streamed_response_wrapper(
            tests.update_test_case_definition,
        )
