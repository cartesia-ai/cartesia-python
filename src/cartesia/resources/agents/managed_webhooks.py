# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.agents import managed_webhook_list_params, managed_webhook_create_params, managed_webhook_update_params
from ...types.agents.managed_webhook import ManagedWebhook
from ...types.agents.managed_webhook_test_result import ManagedWebhookTestResult
from ...types.agents.managed_webhook_list_response import ManagedWebhookListResponse
from ...types.agents.managed_webhook_create_response import ManagedWebhookCreateResponse

__all__ = ["ManagedWebhooksResource", "AsyncManagedWebhooksResource"]


class ManagedWebhooksResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ManagedWebhooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#accessing-raw-response-data-eg-headers
        """
        return ManagedWebhooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ManagedWebhooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#with_streaming_response
        """
        return ManagedWebhooksResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        url: str,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhookCreateResponse:
        """
        Creates a webhook that can be attached to agents

        Args:
          url: Public HTTPS endpoint on port 443 that receives the webhook's requests. Embedded
              credentials are not allowed.

          name: Name shown for the webhook. A blank name is stored as `null`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/agents/webhooks",
            body=maybe_transform(
                {
                    "url": url,
                    "name": name,
                },
                managed_webhook_create_params.ManagedWebhookCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhookCreateResponse,
        )

    def retrieve(
        self,
        webhook_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhook:
        """Returns one webhook.

        The signing secret is never included.

        Args:
          webhook_id: Unique identifier for the webhook

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        return self._get(
            path_template("/v1/agents/webhooks/{webhook_id}", webhook_id=webhook_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhook,
        )

    def update(
        self,
        webhook_id: str,
        *,
        disabled: bool | Omit = omit,
        name: Optional[str] | Omit = omit,
        url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhook:
        """Updates the name, URL, or disabled state.

        Omitted fields keep their values. A
        disabled webhook receives no requests. Changes reach every agent that references
        the webhook and create no agent versions.

        Args:
          webhook_id: Unique identifier for the webhook

          disabled: Whether the webhook is disabled. A disabled webhook receives no requests.

          name: Name shown for the webhook. A blank name is stored as `null`.

          url: Public HTTPS endpoint on port 443 that receives the webhook's requests. Embedded
              credentials are not allowed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        return self._patch(
            path_template("/v1/agents/webhooks/{webhook_id}", webhook_id=webhook_id),
            body=maybe_transform(
                {
                    "disabled": disabled,
                    "name": name,
                    "url": url,
                },
                managed_webhook_update_params.ManagedWebhookUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhook,
        )

    def list(
        self,
        *,
        ending_before: str | Omit = omit,
        limit: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhookListResponse:
        """
        Returns the webhooks in your account, including legacy webhooks

        Args:
          ending_before: A cursor for pagination. Pass the ID of the first item from the previous page to
              fetch the previous page.

          limit: The maximum number of items to return, ranging between 1 and 100

          starting_after: A cursor for pagination. Pass the ID of the last item from the previous page to
              fetch the next page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/agents/webhooks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "ending_before": ending_before,
                        "limit": limit,
                        "starting_after": starting_after,
                    },
                    managed_webhook_list_params.ManagedWebhookListParams,
                ),
            ),
            cast_to=ManagedWebhookListResponse,
        )

    def delete(
        self,
        webhook_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Fails while the webhook's `agents` includes a managed agent.

        Deleting the
        webhook detaches it from any Line SDK agents listed there.

        Args:
          webhook_id: Unique identifier for the webhook

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/agents/webhooks/{webhook_id}", webhook_id=webhook_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def send_test_event(
        self,
        webhook_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhookTestResult:
        """
        Sends a signed `webhook_test` event with the body
        `{"type":"webhook_test","timestamp":"...","data":{"webhook_id":"..."}}`. Check
        `status` to see whether delivery succeeded. Failed test webhooks are not
        retried. If Cartesia cannot confirm the result within about 20 seconds, the API
        returns 504. The event may still arrive. Check your logs before testing again.
        Legacy webhooks cannot be tested. Test events are limited to 10 requests per
        minute per account.

        Args:
          webhook_id: Unique identifier for the webhook

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        return self._post(
            path_template("/v1/agents/webhooks/{webhook_id}/test", webhook_id=webhook_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhookTestResult,
        )


class AsyncManagedWebhooksResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncManagedWebhooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#accessing-raw-response-data-eg-headers
        """
        return AsyncManagedWebhooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncManagedWebhooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#with_streaming_response
        """
        return AsyncManagedWebhooksResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        url: str,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhookCreateResponse:
        """
        Creates a webhook that can be attached to agents

        Args:
          url: Public HTTPS endpoint on port 443 that receives the webhook's requests. Embedded
              credentials are not allowed.

          name: Name shown for the webhook. A blank name is stored as `null`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/agents/webhooks",
            body=await async_maybe_transform(
                {
                    "url": url,
                    "name": name,
                },
                managed_webhook_create_params.ManagedWebhookCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhookCreateResponse,
        )

    async def retrieve(
        self,
        webhook_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhook:
        """Returns one webhook.

        The signing secret is never included.

        Args:
          webhook_id: Unique identifier for the webhook

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        return await self._get(
            path_template("/v1/agents/webhooks/{webhook_id}", webhook_id=webhook_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhook,
        )

    async def update(
        self,
        webhook_id: str,
        *,
        disabled: bool | Omit = omit,
        name: Optional[str] | Omit = omit,
        url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhook:
        """Updates the name, URL, or disabled state.

        Omitted fields keep their values. A
        disabled webhook receives no requests. Changes reach every agent that references
        the webhook and create no agent versions.

        Args:
          webhook_id: Unique identifier for the webhook

          disabled: Whether the webhook is disabled. A disabled webhook receives no requests.

          name: Name shown for the webhook. A blank name is stored as `null`.

          url: Public HTTPS endpoint on port 443 that receives the webhook's requests. Embedded
              credentials are not allowed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        return await self._patch(
            path_template("/v1/agents/webhooks/{webhook_id}", webhook_id=webhook_id),
            body=await async_maybe_transform(
                {
                    "disabled": disabled,
                    "name": name,
                    "url": url,
                },
                managed_webhook_update_params.ManagedWebhookUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhook,
        )

    async def list(
        self,
        *,
        ending_before: str | Omit = omit,
        limit: int | Omit = omit,
        starting_after: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhookListResponse:
        """
        Returns the webhooks in your account, including legacy webhooks

        Args:
          ending_before: A cursor for pagination. Pass the ID of the first item from the previous page to
              fetch the previous page.

          limit: The maximum number of items to return, ranging between 1 and 100

          starting_after: A cursor for pagination. Pass the ID of the last item from the previous page to
              fetch the next page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/agents/webhooks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "ending_before": ending_before,
                        "limit": limit,
                        "starting_after": starting_after,
                    },
                    managed_webhook_list_params.ManagedWebhookListParams,
                ),
            ),
            cast_to=ManagedWebhookListResponse,
        )

    async def delete(
        self,
        webhook_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Fails while the webhook's `agents` includes a managed agent.

        Deleting the
        webhook detaches it from any Line SDK agents listed there.

        Args:
          webhook_id: Unique identifier for the webhook

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/agents/webhooks/{webhook_id}", webhook_id=webhook_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def send_test_event(
        self,
        webhook_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManagedWebhookTestResult:
        """
        Sends a signed `webhook_test` event with the body
        `{"type":"webhook_test","timestamp":"...","data":{"webhook_id":"..."}}`. Check
        `status` to see whether delivery succeeded. Failed test webhooks are not
        retried. If Cartesia cannot confirm the result within about 20 seconds, the API
        returns 504. The event may still arrive. Check your logs before testing again.
        Legacy webhooks cannot be tested. Test events are limited to 10 requests per
        minute per account.

        Args:
          webhook_id: Unique identifier for the webhook

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not webhook_id:
            raise ValueError(f"Expected a non-empty value for `webhook_id` but received {webhook_id!r}")
        return await self._post(
            path_template("/v1/agents/webhooks/{webhook_id}/test", webhook_id=webhook_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ManagedWebhookTestResult,
        )


class ManagedWebhooksResourceWithRawResponse:
    def __init__(self, managed_webhooks: ManagedWebhooksResource) -> None:
        self._managed_webhooks = managed_webhooks

        self.create = to_raw_response_wrapper(
            managed_webhooks.create,
        )
        self.retrieve = to_raw_response_wrapper(
            managed_webhooks.retrieve,
        )
        self.update = to_raw_response_wrapper(
            managed_webhooks.update,
        )
        self.list = to_raw_response_wrapper(
            managed_webhooks.list,
        )
        self.delete = to_raw_response_wrapper(
            managed_webhooks.delete,
        )
        self.send_test_event = to_raw_response_wrapper(
            managed_webhooks.send_test_event,
        )


class AsyncManagedWebhooksResourceWithRawResponse:
    def __init__(self, managed_webhooks: AsyncManagedWebhooksResource) -> None:
        self._managed_webhooks = managed_webhooks

        self.create = async_to_raw_response_wrapper(
            managed_webhooks.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            managed_webhooks.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            managed_webhooks.update,
        )
        self.list = async_to_raw_response_wrapper(
            managed_webhooks.list,
        )
        self.delete = async_to_raw_response_wrapper(
            managed_webhooks.delete,
        )
        self.send_test_event = async_to_raw_response_wrapper(
            managed_webhooks.send_test_event,
        )


class ManagedWebhooksResourceWithStreamingResponse:
    def __init__(self, managed_webhooks: ManagedWebhooksResource) -> None:
        self._managed_webhooks = managed_webhooks

        self.create = to_streamed_response_wrapper(
            managed_webhooks.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            managed_webhooks.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            managed_webhooks.update,
        )
        self.list = to_streamed_response_wrapper(
            managed_webhooks.list,
        )
        self.delete = to_streamed_response_wrapper(
            managed_webhooks.delete,
        )
        self.send_test_event = to_streamed_response_wrapper(
            managed_webhooks.send_test_event,
        )


class AsyncManagedWebhooksResourceWithStreamingResponse:
    def __init__(self, managed_webhooks: AsyncManagedWebhooksResource) -> None:
        self._managed_webhooks = managed_webhooks

        self.create = async_to_streamed_response_wrapper(
            managed_webhooks.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            managed_webhooks.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            managed_webhooks.update,
        )
        self.list = async_to_streamed_response_wrapper(
            managed_webhooks.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            managed_webhooks.delete,
        )
        self.send_test_event = async_to_streamed_response_wrapper(
            managed_webhooks.send_test_event,
        )
