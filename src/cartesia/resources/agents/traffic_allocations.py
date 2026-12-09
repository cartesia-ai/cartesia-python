# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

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
from ...pagination import SyncCursorIDPage, AsyncCursorIDPage
from ..._base_client import AsyncPaginator, make_request_options
from ...types.agents import traffic_allocation_list_params, traffic_allocation_update_params
from ...types.agents.traffic_allocation import TrafficAllocation

__all__ = ["TrafficAllocationsResource", "AsyncTrafficAllocationsResource"]


class TrafficAllocationsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TrafficAllocationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#accessing-raw-response-data-eg-headers
        """
        return TrafficAllocationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TrafficAllocationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#with_streaming_response
        """
        return TrafficAllocationsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TrafficAllocation:
        """
        Get Current Traffic Allocation

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            path_template("/agents/{agent_id}/traffic-allocation", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TrafficAllocation,
        )

    def update(
        self,
        agent_id: str,
        *,
        targets: Iterable[traffic_allocation_update_params.Target],
        assignment_strategy: Literal["sticky_by_caller", "random_per_call"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TrafficAllocation:
        """
        Update Traffic Allocation

        Args:
          targets: One to five unique versions whose percentages total exactly 100.

          assignment_strategy: How Cartesia assigns phone calls to version targets. `sticky_by_caller` keeps an
              external phone number on the same version while the traffic split stays the
              same. It uses the caller number for inbound calls and the destination number for
              outbound calls. `random_per_call` assigns each new phone call separately. Web
              calls that use traffic allocation are always assigned per call, so this setting
              does not affect them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._put(
            path_template("/agents/{agent_id}/traffic-allocation", agent_id=agent_id),
            body=maybe_transform(
                {
                    "targets": targets,
                    "assignment_strategy": assignment_strategy,
                },
                traffic_allocation_update_params.TrafficAllocationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TrafficAllocation,
        )

    def list(
        self,
        agent_id: str,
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
    ) -> SyncCursorIDPage[TrafficAllocation]:
        """
        List Traffic Allocations

        Args:
          ending_before: The allocation ID before which to end the page. Cannot be combined with
              `starting_after`.

          limit: The number of allocation revisions to return, from 1 to 100.

          starting_after: The allocation ID after which to start the page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get_api_list(
            path_template("/agents/{agent_id}/traffic-allocations", agent_id=agent_id),
            page=SyncCursorIDPage[TrafficAllocation],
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
                    traffic_allocation_list_params.TrafficAllocationListParams,
                ),
            ),
            model=TrafficAllocation,
        )

    def clear(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Clear Traffic Allocation

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/agents/{agent_id}/traffic-allocation", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncTrafficAllocationsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTrafficAllocationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTrafficAllocationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTrafficAllocationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#with_streaming_response
        """
        return AsyncTrafficAllocationsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TrafficAllocation:
        """
        Get Current Traffic Allocation

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            path_template("/agents/{agent_id}/traffic-allocation", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TrafficAllocation,
        )

    async def update(
        self,
        agent_id: str,
        *,
        targets: Iterable[traffic_allocation_update_params.Target],
        assignment_strategy: Literal["sticky_by_caller", "random_per_call"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TrafficAllocation:
        """
        Update Traffic Allocation

        Args:
          targets: One to five unique versions whose percentages total exactly 100.

          assignment_strategy: How Cartesia assigns phone calls to version targets. `sticky_by_caller` keeps an
              external phone number on the same version while the traffic split stays the
              same. It uses the caller number for inbound calls and the destination number for
              outbound calls. `random_per_call` assigns each new phone call separately. Web
              calls that use traffic allocation are always assigned per call, so this setting
              does not affect them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._put(
            path_template("/agents/{agent_id}/traffic-allocation", agent_id=agent_id),
            body=await async_maybe_transform(
                {
                    "targets": targets,
                    "assignment_strategy": assignment_strategy,
                },
                traffic_allocation_update_params.TrafficAllocationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TrafficAllocation,
        )

    def list(
        self,
        agent_id: str,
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
    ) -> AsyncPaginator[TrafficAllocation, AsyncCursorIDPage[TrafficAllocation]]:
        """
        List Traffic Allocations

        Args:
          ending_before: The allocation ID before which to end the page. Cannot be combined with
              `starting_after`.

          limit: The number of allocation revisions to return, from 1 to 100.

          starting_after: The allocation ID after which to start the page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get_api_list(
            path_template("/agents/{agent_id}/traffic-allocations", agent_id=agent_id),
            page=AsyncCursorIDPage[TrafficAllocation],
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
                    traffic_allocation_list_params.TrafficAllocationListParams,
                ),
            ),
            model=TrafficAllocation,
        )

    async def clear(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Clear Traffic Allocation

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/agents/{agent_id}/traffic-allocation", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class TrafficAllocationsResourceWithRawResponse:
    def __init__(self, traffic_allocations: TrafficAllocationsResource) -> None:
        self._traffic_allocations = traffic_allocations

        self.retrieve = to_raw_response_wrapper(
            traffic_allocations.retrieve,
        )
        self.update = to_raw_response_wrapper(
            traffic_allocations.update,
        )
        self.list = to_raw_response_wrapper(
            traffic_allocations.list,
        )
        self.clear = to_raw_response_wrapper(
            traffic_allocations.clear,
        )


class AsyncTrafficAllocationsResourceWithRawResponse:
    def __init__(self, traffic_allocations: AsyncTrafficAllocationsResource) -> None:
        self._traffic_allocations = traffic_allocations

        self.retrieve = async_to_raw_response_wrapper(
            traffic_allocations.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            traffic_allocations.update,
        )
        self.list = async_to_raw_response_wrapper(
            traffic_allocations.list,
        )
        self.clear = async_to_raw_response_wrapper(
            traffic_allocations.clear,
        )


class TrafficAllocationsResourceWithStreamingResponse:
    def __init__(self, traffic_allocations: TrafficAllocationsResource) -> None:
        self._traffic_allocations = traffic_allocations

        self.retrieve = to_streamed_response_wrapper(
            traffic_allocations.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            traffic_allocations.update,
        )
        self.list = to_streamed_response_wrapper(
            traffic_allocations.list,
        )
        self.clear = to_streamed_response_wrapper(
            traffic_allocations.clear,
        )


class AsyncTrafficAllocationsResourceWithStreamingResponse:
    def __init__(self, traffic_allocations: AsyncTrafficAllocationsResource) -> None:
        self._traffic_allocations = traffic_allocations

        self.retrieve = async_to_streamed_response_wrapper(
            traffic_allocations.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            traffic_allocations.update,
        )
        self.list = async_to_streamed_response_wrapper(
            traffic_allocations.list,
        )
        self.clear = async_to_streamed_response_wrapper(
            traffic_allocations.clear,
        )
