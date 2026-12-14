# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

import httpx

from ..types import (
    app_list_params,
    app_create_params,
    app_delete_params,
    app_update_params,
    app_list_usages_params,
    app_list_templates_params,
    app_get_tool_schema_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ..types.app_response import AppResponse
from ..types.app_list_response import AppListResponse
from ..types.app_test_auth_response import AppTestAuthResponse
from ..types.app_list_usages_response import AppListUsagesResponse
from ..types.app_list_templates_response import AppListTemplatesResponse
from ..types.app_get_tool_schema_response import AppGetToolSchemaResponse

__all__ = ["AppResource", "AsyncAppResource"]


class AppResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AppResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AppResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AppResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AppResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        provider: str,
        type: Literal["crm", "calendar", "knowledge_base", "support", "communication"],
        auth_config: app_create_params.AuthConfig | Omit = omit,
        crm_config: app_create_params.CRMConfig | Omit = omit,
        name: str | Omit = omit,
        tenant_id: str | Omit = omit,
        tenant_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppResponse:
        """
        Create an App: the connection to one external system (a CRM, calendar, support
        desk, and so on), holding its credentials and settings. Providers with
        caller-managed credentials accept auth_config. Providers using redirect-based
        OAuth must omit auth_config and be authorized through connect-app. Providers
        supporting both methods, such as Cal.com, also accept caller-managed API keys.
        Credentials are stored encrypted and never returned. Up to 20 apps per provider
        by default, unless a custom limit is configured for the organization.

        Args:
          provider: Provider name. Must be valid for the App's type; the supported providers per
              type are listed by list-app-templates.

          type: App integration category.

          auth_config: Caller-managed credentials or connection settings. Providers using the OAuth
              callback reject auth_config and must be authorized through connect-app.

          name: Display name.

          tenant_id: Sub-account id, for providers that scope requests by a sub-account id on a
              shared host.

          tenant_url: Per-tenant API base URL.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/create-app",
            body=maybe_transform(
                {
                    "provider": provider,
                    "type": type,
                    "auth_config": auth_config,
                    "crm_config": crm_config,
                    "name": name,
                    "tenant_id": tenant_id,
                    "tenant_url": tenant_url,
                },
                app_create_params.AppCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppResponse,
        )

    def update(
        self,
        app_id: str,
        *,
        auth_config: app_update_params.AuthConfig | Omit = omit,
        crm_config: app_update_params.CRMConfig | Omit = omit,
        name: str | Omit = omit,
        tenant_id: str | Omit = omit,
        tenant_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppResponse:
        """Partially update an App.

        Omitted fields remain unchanged. Updating auth_config
        or tenant metadata invalidates the cached provider token immediately. OAuth-only
        providers reject auth_config and must be reauthorized through connect-app.
        Providers supporting caller-managed credentials as well, such as Cal.com,
        continue to accept those credentials.

        Args:
          auth_config: Caller-managed credentials or connection settings. Providers using the OAuth
              callback reject auth_config and must be authorized through connect-app.

          tenant_id: Sub-account id, for providers that scope requests by a sub-account id on a
              shared host.

          tenant_url: Per-tenant API base URL.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return self._patch(
            path_template("/update-app/{app_id}", app_id=app_id),
            body=maybe_transform(
                {
                    "auth_config": auth_config,
                    "crm_config": crm_config,
                    "name": name,
                    "tenant_id": tenant_id,
                    "tenant_url": tenant_url,
                },
                app_update_params.AppUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppResponse,
        )

    def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        privacy_scope: Literal["standard", "pci"] | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppListResponse:
        """
        List Apps in the organization (paginated).

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          privacy_scope: Only include functions with this scope and apps providing them. Omit to include
              all scopes.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/list-apps",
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
                        "privacy_scope": privacy_scope,
                        "sort_order": sort_order,
                    },
                    app_list_params.AppListParams,
                ),
            ),
            cast_to=AppListResponse,
        )

    def delete(
        self,
        app_id: str,
        *,
        force_delete: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete an App.

        Fails when agents, knowledge bases, or alert rules still
        reference it, unless force_delete is set. If a CRM config is linked to this App,
        the link is cleared.

        Args:
          force_delete: Delete even when the App is still referenced.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/delete-app/{app_id}", app_id=app_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=maybe_transform({"force_delete": force_delete}, app_delete_params.AppDeleteParams),
            ),
            cast_to=NoneType,
        )

    def get(
        self,
        app_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppResponse:
        """
        Get an App by id.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return self._get(
            path_template("/get-app/{app_id}", app_id=app_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppResponse,
        )

    def get_tool_schema(
        self,
        app_id: str,
        *,
        app_tool_template_name: str,
        parameters: Iterable[app_get_tool_schema_params.Parameter] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppGetToolSchemaResponse:
        """
        Build the `parameters` of an App tool, one round per call, after picking a tool
        from list-app-templates and an App of its provider from list-apps or create-app.
        Start with `parameters` empty. Fill each `input_schema` a response returns by
        giving every required property, and any optional one you want, either `const` (a
        fixed value or a {{variable}}) or a `description` the agent's LLM uses to infer
        the value; keep its `required` list and append it to `parameters`. Call again
        until a response has `complete` true; that response may also include a
        `response_schema` of the tool's output. Then save the tool with `type`
        integration_app, a `name`, `app_id`, `provider`, `app_tool_template_name` and
        these `parameters`, in `general_tools` (update-retell-llm), in a conversation
        flow's `tools` with a `tool_id` (update-conversation-flow), or in
        `pre_session_tools` / `post_session_tools` (update-agent or update-chat-agent).
        Saving replays these rounds and rejects parameters that do not match.
        Input-schema property descriptions provide the default text for LLM inference,
        and each property's default_input_mode ("const" or "description") is the input
        mode to preselect for it. A property may also carry extra_info ({ text?, link?
        }), guidance on how to fill it, e.g. a docs link on how to find an id.
        enum_labels maps enum values to display labels; forbid_literal_const allows only
        description or a {{variable}}.

        Args:
          app_tool_template_name: The app tool template name (the provider's catalog tool name).

          parameters: The filled-in input schemas from earlier rounds, in order; empty on the first
              call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return self._post(
            path_template("/get-app-tool-schema/{app_id}", app_id=app_id),
            body=maybe_transform(
                {
                    "app_tool_template_name": app_tool_template_name,
                    "parameters": parameters,
                },
                app_get_tool_schema_params.AppGetToolSchemaParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppGetToolSchemaResponse,
        )

    def list_templates(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        privacy_scope: Literal["standard", "pci"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppListTemplatesResponse:
        """
        Start here to give an agent an integration tool (a CRM, calendar, support desk
        and so on). Lists the static catalog of providers and the tools each offers; a
        tool's `name` is the `app_tool_template_name` for get-app-tool-schema. Not the
        organization's connected Apps (list-apps).

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          privacy_scope: Only include functions with this scope and apps providing them. Omit to include
              all scopes.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/list-app-templates",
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
                        "privacy_scope": privacy_scope,
                    },
                    app_list_templates_params.AppListTemplatesParams,
                ),
            ),
            cast_to=AppListTemplatesResponse,
        )

    def list_usages(
        self,
        app_id: str,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppListUsagesResponse:
        """
        List the agents, knowledge bases, and alert rules referencing an App, most
        recently configured first by default.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return self._get(
            path_template("/list-app-usages/{app_id}", app_id=app_id),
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
                        "sort_order": sort_order,
                    },
                    app_list_usages_params.AppListUsagesParams,
                ),
            ),
            cast_to=AppListUsagesResponse,
        )

    def test_auth(
        self,
        app_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppTestAuthResponse:
        """
        Probe the App's stored credentials by making a minimal authenticated call to the
        provider. Returns success=true on a successful round-trip, and records the
        outcome on the App's connection_status either way.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return self._post(
            path_template("/test-app-auth/{app_id}", app_id=app_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppTestAuthResponse,
        )


class AsyncAppResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAppResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#accessing-raw-response-data-eg-headers
        """
        return AsyncAppResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAppResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/RetellAI/retell-python-sdk#with_streaming_response
        """
        return AsyncAppResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        provider: str,
        type: Literal["crm", "calendar", "knowledge_base", "support", "communication"],
        auth_config: app_create_params.AuthConfig | Omit = omit,
        crm_config: app_create_params.CRMConfig | Omit = omit,
        name: str | Omit = omit,
        tenant_id: str | Omit = omit,
        tenant_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppResponse:
        """
        Create an App: the connection to one external system (a CRM, calendar, support
        desk, and so on), holding its credentials and settings. Providers with
        caller-managed credentials accept auth_config. Providers using redirect-based
        OAuth must omit auth_config and be authorized through connect-app. Providers
        supporting both methods, such as Cal.com, also accept caller-managed API keys.
        Credentials are stored encrypted and never returned. Up to 20 apps per provider
        by default, unless a custom limit is configured for the organization.

        Args:
          provider: Provider name. Must be valid for the App's type; the supported providers per
              type are listed by list-app-templates.

          type: App integration category.

          auth_config: Caller-managed credentials or connection settings. Providers using the OAuth
              callback reject auth_config and must be authorized through connect-app.

          name: Display name.

          tenant_id: Sub-account id, for providers that scope requests by a sub-account id on a
              shared host.

          tenant_url: Per-tenant API base URL.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/create-app",
            body=await async_maybe_transform(
                {
                    "provider": provider,
                    "type": type,
                    "auth_config": auth_config,
                    "crm_config": crm_config,
                    "name": name,
                    "tenant_id": tenant_id,
                    "tenant_url": tenant_url,
                },
                app_create_params.AppCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppResponse,
        )

    async def update(
        self,
        app_id: str,
        *,
        auth_config: app_update_params.AuthConfig | Omit = omit,
        crm_config: app_update_params.CRMConfig | Omit = omit,
        name: str | Omit = omit,
        tenant_id: str | Omit = omit,
        tenant_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppResponse:
        """Partially update an App.

        Omitted fields remain unchanged. Updating auth_config
        or tenant metadata invalidates the cached provider token immediately. OAuth-only
        providers reject auth_config and must be reauthorized through connect-app.
        Providers supporting caller-managed credentials as well, such as Cal.com,
        continue to accept those credentials.

        Args:
          auth_config: Caller-managed credentials or connection settings. Providers using the OAuth
              callback reject auth_config and must be authorized through connect-app.

          tenant_id: Sub-account id, for providers that scope requests by a sub-account id on a
              shared host.

          tenant_url: Per-tenant API base URL.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return await self._patch(
            path_template("/update-app/{app_id}", app_id=app_id),
            body=await async_maybe_transform(
                {
                    "auth_config": auth_config,
                    "crm_config": crm_config,
                    "name": name,
                    "tenant_id": tenant_id,
                    "tenant_url": tenant_url,
                },
                app_update_params.AppUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppResponse,
        )

    async def list(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        privacy_scope: Literal["standard", "pci"] | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppListResponse:
        """
        List Apps in the organization (paginated).

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          privacy_scope: Only include functions with this scope and apps providing them. Omit to include
              all scopes.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/list-apps",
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
                        "privacy_scope": privacy_scope,
                        "sort_order": sort_order,
                    },
                    app_list_params.AppListParams,
                ),
            ),
            cast_to=AppListResponse,
        )

    async def delete(
        self,
        app_id: str,
        *,
        force_delete: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> None:
        """Delete an App.

        Fails when agents, knowledge bases, or alert rules still
        reference it, unless force_delete is set. If a CRM config is linked to this App,
        the link is cleared.

        Args:
          force_delete: Delete even when the App is still referenced.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/delete-app/{app_id}", app_id=app_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
                query=await async_maybe_transform({"force_delete": force_delete}, app_delete_params.AppDeleteParams),
            ),
            cast_to=NoneType,
        )

    async def get(
        self,
        app_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppResponse:
        """
        Get an App by id.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return await self._get(
            path_template("/get-app/{app_id}", app_id=app_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppResponse,
        )

    async def get_tool_schema(
        self,
        app_id: str,
        *,
        app_tool_template_name: str,
        parameters: Iterable[app_get_tool_schema_params.Parameter] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppGetToolSchemaResponse:
        """
        Build the `parameters` of an App tool, one round per call, after picking a tool
        from list-app-templates and an App of its provider from list-apps or create-app.
        Start with `parameters` empty. Fill each `input_schema` a response returns by
        giving every required property, and any optional one you want, either `const` (a
        fixed value or a {{variable}}) or a `description` the agent's LLM uses to infer
        the value; keep its `required` list and append it to `parameters`. Call again
        until a response has `complete` true; that response may also include a
        `response_schema` of the tool's output. Then save the tool with `type`
        integration_app, a `name`, `app_id`, `provider`, `app_tool_template_name` and
        these `parameters`, in `general_tools` (update-retell-llm), in a conversation
        flow's `tools` with a `tool_id` (update-conversation-flow), or in
        `pre_session_tools` / `post_session_tools` (update-agent or update-chat-agent).
        Saving replays these rounds and rejects parameters that do not match.
        Input-schema property descriptions provide the default text for LLM inference,
        and each property's default_input_mode ("const" or "description") is the input
        mode to preselect for it. A property may also carry extra_info ({ text?, link?
        }), guidance on how to fill it, e.g. a docs link on how to find an id.
        enum_labels maps enum values to display labels; forbid_literal_const allows only
        description or a {{variable}}.

        Args:
          app_tool_template_name: The app tool template name (the provider's catalog tool name).

          parameters: The filled-in input schemas from earlier rounds, in order; empty on the first
              call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return await self._post(
            path_template("/get-app-tool-schema/{app_id}", app_id=app_id),
            body=await async_maybe_transform(
                {
                    "app_tool_template_name": app_tool_template_name,
                    "parameters": parameters,
                },
                app_get_tool_schema_params.AppGetToolSchemaParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppGetToolSchemaResponse,
        )

    async def list_templates(
        self,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        privacy_scope: Literal["standard", "pci"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppListTemplatesResponse:
        """
        Start here to give an agent an integration tool (a CRM, calendar, support desk
        and so on). Lists the static catalog of providers and the tools each offers; a
        tool's `name` is the `app_tool_template_name` for get-app-tool-schema. Not the
        organization's connected Apps (list-apps).

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          privacy_scope: Only include functions with this scope and apps providing them. Omit to include
              all scopes.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/list-app-templates",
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
                        "privacy_scope": privacy_scope,
                    },
                    app_list_templates_params.AppListTemplatesParams,
                ),
            ),
            cast_to=AppListTemplatesResponse,
        )

    async def list_usages(
        self,
        app_id: str,
        *,
        limit: int | Omit = omit,
        pagination_key: str | Omit = omit,
        sort_order: Literal["ascending", "descending"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppListUsagesResponse:
        """
        List the agents, knowledge bases, and alert rules referencing an App, most
        recently configured first by default.

        Args:
          limit: Maximum number of items to return.

          pagination_key: Pagination key for fetching the next page.

          sort_order: Sort order for results.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return await self._get(
            path_template("/list-app-usages/{app_id}", app_id=app_id),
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
                        "sort_order": sort_order,
                    },
                    app_list_usages_params.AppListUsagesParams,
                ),
            ),
            cast_to=AppListUsagesResponse,
        )

    async def test_auth(
        self,
        app_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        max_retries: int | NotGiven = not_given,
    ) -> AppTestAuthResponse:
        """
        Probe the App's stored credentials by making a minimal authenticated call to the
        provider. Returns success=true on a successful round-trip, and records the
        outcome on the App's connection_status either way.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not app_id:
            raise ValueError(f"Expected a non-empty value for `app_id` but received {app_id!r}")
        return await self._post(
            path_template("/test-app-auth/{app_id}", app_id=app_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            ),
            cast_to=AppTestAuthResponse,
        )


class AppResourceWithRawResponse:
    def __init__(self, app: AppResource) -> None:
        self._app = app

        self.create = to_raw_response_wrapper(
            app.create,
        )
        self.update = to_raw_response_wrapper(
            app.update,
        )
        self.list = to_raw_response_wrapper(
            app.list,
        )
        self.delete = to_raw_response_wrapper(
            app.delete,
        )
        self.get = to_raw_response_wrapper(
            app.get,
        )
        self.get_tool_schema = to_raw_response_wrapper(
            app.get_tool_schema,
        )
        self.list_templates = to_raw_response_wrapper(
            app.list_templates,
        )
        self.list_usages = to_raw_response_wrapper(
            app.list_usages,
        )
        self.test_auth = to_raw_response_wrapper(
            app.test_auth,
        )


class AsyncAppResourceWithRawResponse:
    def __init__(self, app: AsyncAppResource) -> None:
        self._app = app

        self.create = async_to_raw_response_wrapper(
            app.create,
        )
        self.update = async_to_raw_response_wrapper(
            app.update,
        )
        self.list = async_to_raw_response_wrapper(
            app.list,
        )
        self.delete = async_to_raw_response_wrapper(
            app.delete,
        )
        self.get = async_to_raw_response_wrapper(
            app.get,
        )
        self.get_tool_schema = async_to_raw_response_wrapper(
            app.get_tool_schema,
        )
        self.list_templates = async_to_raw_response_wrapper(
            app.list_templates,
        )
        self.list_usages = async_to_raw_response_wrapper(
            app.list_usages,
        )
        self.test_auth = async_to_raw_response_wrapper(
            app.test_auth,
        )


class AppResourceWithStreamingResponse:
    def __init__(self, app: AppResource) -> None:
        self._app = app

        self.create = to_streamed_response_wrapper(
            app.create,
        )
        self.update = to_streamed_response_wrapper(
            app.update,
        )
        self.list = to_streamed_response_wrapper(
            app.list,
        )
        self.delete = to_streamed_response_wrapper(
            app.delete,
        )
        self.get = to_streamed_response_wrapper(
            app.get,
        )
        self.get_tool_schema = to_streamed_response_wrapper(
            app.get_tool_schema,
        )
        self.list_templates = to_streamed_response_wrapper(
            app.list_templates,
        )
        self.list_usages = to_streamed_response_wrapper(
            app.list_usages,
        )
        self.test_auth = to_streamed_response_wrapper(
            app.test_auth,
        )


class AsyncAppResourceWithStreamingResponse:
    def __init__(self, app: AsyncAppResource) -> None:
        self._app = app

        self.create = async_to_streamed_response_wrapper(
            app.create,
        )
        self.update = async_to_streamed_response_wrapper(
            app.update,
        )
        self.list = async_to_streamed_response_wrapper(
            app.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            app.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            app.get,
        )
        self.get_tool_schema = async_to_streamed_response_wrapper(
            app.get_tool_schema,
        )
        self.list_templates = async_to_streamed_response_wrapper(
            app.list_templates,
        )
        self.list_usages = async_to_streamed_response_wrapper(
            app.list_usages,
        )
        self.test_auth = async_to_streamed_response_wrapper(
            app.test_auth,
        )
