# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.usage import concurrency_retrieve_params
from ..._base_client import make_request_options
from ...types.usage.concurrency_retrieve_response import ConcurrencyRetrieveResponse

__all__ = ["ConcurrencyResource", "AsyncConcurrencyResource"]


class ConcurrencyResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ConcurrencyResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#accessing-raw-response-data-eg-headers
        """
        return ConcurrencyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ConcurrencyResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#with_streaming_response
        """
        return ConcurrencyResourceWithStreamingResponse(self)

    def retrieve(
        self,
        *,
        end_ts: Union[str, datetime],
        start_ts: Union[str, datetime],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConcurrencyRetrieveResponse:
        """
        Returns your peak concurrency in five-minute buckets.

        Args:
          end_ts: End of the time window, as an RFC 3339 datetime (with timezone). Buckets that
              start before this time are returned. Must be after `start_ts`, and `start_ts` to
              `end_ts` cannot span more than 31 days.

          start_ts: Start of the time window, as an RFC 3339 datetime (with timezone). Buckets that
              start at or after this time are returned. History is kept for 31 days, so
              buckets older than that aren't returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/usage/concurrency",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "end_ts": end_ts,
                        "start_ts": start_ts,
                    },
                    concurrency_retrieve_params.ConcurrencyRetrieveParams,
                ),
            ),
            cast_to=ConcurrencyRetrieveResponse,
        )


class AsyncConcurrencyResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncConcurrencyResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#accessing-raw-response-data-eg-headers
        """
        return AsyncConcurrencyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncConcurrencyResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/cartesia-ai/cartesia-python#with_streaming_response
        """
        return AsyncConcurrencyResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        *,
        end_ts: Union[str, datetime],
        start_ts: Union[str, datetime],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConcurrencyRetrieveResponse:
        """
        Returns your peak concurrency in five-minute buckets.

        Args:
          end_ts: End of the time window, as an RFC 3339 datetime (with timezone). Buckets that
              start before this time are returned. Must be after `start_ts`, and `start_ts` to
              `end_ts` cannot span more than 31 days.

          start_ts: Start of the time window, as an RFC 3339 datetime (with timezone). Buckets that
              start at or after this time are returned. History is kept for 31 days, so
              buckets older than that aren't returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/usage/concurrency",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "end_ts": end_ts,
                        "start_ts": start_ts,
                    },
                    concurrency_retrieve_params.ConcurrencyRetrieveParams,
                ),
            ),
            cast_to=ConcurrencyRetrieveResponse,
        )


class ConcurrencyResourceWithRawResponse:
    def __init__(self, concurrency: ConcurrencyResource) -> None:
        self._concurrency = concurrency

        self.retrieve = to_raw_response_wrapper(
            concurrency.retrieve,
        )


class AsyncConcurrencyResourceWithRawResponse:
    def __init__(self, concurrency: AsyncConcurrencyResource) -> None:
        self._concurrency = concurrency

        self.retrieve = async_to_raw_response_wrapper(
            concurrency.retrieve,
        )


class ConcurrencyResourceWithStreamingResponse:
    def __init__(self, concurrency: ConcurrencyResource) -> None:
        self._concurrency = concurrency

        self.retrieve = to_streamed_response_wrapper(
            concurrency.retrieve,
        )


class AsyncConcurrencyResourceWithStreamingResponse:
    def __init__(self, concurrency: AsyncConcurrencyResource) -> None:
        self._concurrency = concurrency

        self.retrieve = async_to_streamed_response_wrapper(
            concurrency.retrieve,
        )
