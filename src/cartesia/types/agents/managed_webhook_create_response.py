# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ManagedWebhookCreateResponse", "Agent"]


class Agent(BaseModel):
    id: str
    """Unique identifier for the agent"""

    fields: List[Literal["event_webhook_id", "initiation_webhook_id", "webhook_id"]]
    """The fields in the agent's current configuration that use the webhook.

    Empty when only an older version of the agent that still takes calls uses it.
    """

    name: str
    """Name of the agent"""

    older_version_in_use: bool
    """Whether an older version of the agent that still takes calls uses the webhook.

    While it does, deleting the webhook is refused, even after the webhook is
    removed from the agent's current configuration.
    """


class ManagedWebhookCreateResponse(BaseModel):
    id: str
    """Unique identifier for the webhook"""

    agents: List[Agent]
    """
    Agents that use the webhook, in their current configuration or in an older
    version that still takes calls, and which fields reference it:
    `event_webhook_id` and `initiation_webhook_id` on managed agents, `webhook_id`
    on Line SDK agents. Deleting the webhook is refused while a managed agent is
    listed. Ordered by agent name.
    """

    created_at: datetime
    """An RFC 3339 / ISO 8601 date-time string with timezone (e.g.

    `2025-04-16T12:34:56.789Z`).
    """

    disabled: bool
    """Whether the webhook is disabled. A disabled webhook receives no requests."""

    legacy: bool
    """`true` for a webhook created with the legacy `POST /agents/webhooks` API.

    A legacy webhook receives the [legacy events](/agents/webhooks#legacy-webhooks)
    instead of `call_ended`, authenticates with `X-Webhook-Secret`, and can't be a
    pre-call webhook
    """

    name: Optional[str] = None
    """Name shown for the webhook"""

    secret: str
    """Secret used to [verify webhook signatures](/agents/webhooks#verify-requests).

    It is only returned when the webhook is created, so store it securely. To change
    it, create a new webhook and move your agents to it.
    """

    updated_at: datetime
    """An RFC 3339 / ISO 8601 date-time string with timezone (e.g.

    `2025-04-16T12:34:56.789Z`).
    """

    url: str
    """The configured webhook URL"""
