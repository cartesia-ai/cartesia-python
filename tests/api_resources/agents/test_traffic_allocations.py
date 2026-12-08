# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from cartesia import Cartesia, AsyncCartesia
from tests.utils import assert_matches_type
from cartesia.pagination import SyncCursorIDPage, AsyncCursorIDPage
from cartesia.types.agents import TrafficAllocation

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTrafficAllocations:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Cartesia) -> None:
        traffic_allocation = client.agents.traffic_allocations.retrieve(
            "agent_id",
        )
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Cartesia) -> None:
        response = client.agents.traffic_allocations.with_raw_response.retrieve(
            "agent_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = response.parse()
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Cartesia) -> None:
        with client.agents.traffic_allocations.with_streaming_response.retrieve(
            "agent_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = response.parse()
            assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Cartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agents.traffic_allocations.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Cartesia) -> None:
        traffic_allocation = client.agents.traffic_allocations.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
        )
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Cartesia) -> None:
        traffic_allocation = client.agents.traffic_allocations.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
            assignment_strategy="sticky_by_caller",
        )
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Cartesia) -> None:
        response = client.agents.traffic_allocations.with_raw_response.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = response.parse()
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Cartesia) -> None:
        with client.agents.traffic_allocations.with_streaming_response.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = response.parse()
            assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Cartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agents.traffic_allocations.with_raw_response.update(
                agent_id="",
                targets=[
                    {
                        "percentage": 1,
                        "version_id": "version_id",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Cartesia) -> None:
        traffic_allocation = client.agents.traffic_allocations.list(
            agent_id="agent_id",
        )
        assert_matches_type(SyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Cartesia) -> None:
        traffic_allocation = client.agents.traffic_allocations.list(
            agent_id="agent_id",
            ending_before="ending_before",
            limit=1,
            starting_after="starting_after",
        )
        assert_matches_type(SyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Cartesia) -> None:
        response = client.agents.traffic_allocations.with_raw_response.list(
            agent_id="agent_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = response.parse()
        assert_matches_type(SyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Cartesia) -> None:
        with client.agents.traffic_allocations.with_streaming_response.list(
            agent_id="agent_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = response.parse()
            assert_matches_type(SyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Cartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agents.traffic_allocations.with_raw_response.list(
                agent_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_clear(self, client: Cartesia) -> None:
        traffic_allocation = client.agents.traffic_allocations.clear(
            "agent_id",
        )
        assert traffic_allocation is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_clear(self, client: Cartesia) -> None:
        response = client.agents.traffic_allocations.with_raw_response.clear(
            "agent_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = response.parse()
        assert traffic_allocation is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_clear(self, client: Cartesia) -> None:
        with client.agents.traffic_allocations.with_streaming_response.clear(
            "agent_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = response.parse()
            assert traffic_allocation is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_clear(self, client: Cartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            client.agents.traffic_allocations.with_raw_response.clear(
                "",
            )


class TestAsyncTrafficAllocations:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncCartesia) -> None:
        traffic_allocation = await async_client.agents.traffic_allocations.retrieve(
            "agent_id",
        )
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncCartesia) -> None:
        response = await async_client.agents.traffic_allocations.with_raw_response.retrieve(
            "agent_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = await response.parse()
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncCartesia) -> None:
        async with async_client.agents.traffic_allocations.with_streaming_response.retrieve(
            "agent_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = await response.parse()
            assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncCartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agents.traffic_allocations.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncCartesia) -> None:
        traffic_allocation = await async_client.agents.traffic_allocations.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
        )
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncCartesia) -> None:
        traffic_allocation = await async_client.agents.traffic_allocations.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
            assignment_strategy="sticky_by_caller",
        )
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncCartesia) -> None:
        response = await async_client.agents.traffic_allocations.with_raw_response.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = await response.parse()
        assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncCartesia) -> None:
        async with async_client.agents.traffic_allocations.with_streaming_response.update(
            agent_id="agent_id",
            targets=[
                {
                    "percentage": 1,
                    "version_id": "version_id",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = await response.parse()
            assert_matches_type(TrafficAllocation, traffic_allocation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncCartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agents.traffic_allocations.with_raw_response.update(
                agent_id="",
                targets=[
                    {
                        "percentage": 1,
                        "version_id": "version_id",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncCartesia) -> None:
        traffic_allocation = await async_client.agents.traffic_allocations.list(
            agent_id="agent_id",
        )
        assert_matches_type(AsyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncCartesia) -> None:
        traffic_allocation = await async_client.agents.traffic_allocations.list(
            agent_id="agent_id",
            ending_before="ending_before",
            limit=1,
            starting_after="starting_after",
        )
        assert_matches_type(AsyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncCartesia) -> None:
        response = await async_client.agents.traffic_allocations.with_raw_response.list(
            agent_id="agent_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = await response.parse()
        assert_matches_type(AsyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncCartesia) -> None:
        async with async_client.agents.traffic_allocations.with_streaming_response.list(
            agent_id="agent_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = await response.parse()
            assert_matches_type(AsyncCursorIDPage[TrafficAllocation], traffic_allocation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncCartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agents.traffic_allocations.with_raw_response.list(
                agent_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_clear(self, async_client: AsyncCartesia) -> None:
        traffic_allocation = await async_client.agents.traffic_allocations.clear(
            "agent_id",
        )
        assert traffic_allocation is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_clear(self, async_client: AsyncCartesia) -> None:
        response = await async_client.agents.traffic_allocations.with_raw_response.clear(
            "agent_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        traffic_allocation = await response.parse()
        assert traffic_allocation is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_clear(self, async_client: AsyncCartesia) -> None:
        async with async_client.agents.traffic_allocations.with_streaming_response.clear(
            "agent_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            traffic_allocation = await response.parse()
            assert traffic_allocation is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_clear(self, async_client: AsyncCartesia) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `agent_id` but received ''"):
            await async_client.agents.traffic_allocations.with_raw_response.clear(
                "",
            )
