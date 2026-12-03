# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .voice_accent import VoiceAccent

__all__ = ["FineTune"]


class FineTune(BaseModel):
    """Information about a fine-tune"""

    id: str
    """Unique identifier for the fine-tune"""

    dataset: str
    """ID of the dataset used for fine-tuning"""

    description: str
    """Description of the fine-tune"""

    language: str
    """Language code of the fine-tune"""

    llm_model_id: str = FieldInfo(alias="model_id")
    """Base model identifier for the fine-tune"""

    name: str
    """Name of the fine-tune"""

    status: Literal["created", "training", "completed", "failed"]
    """Current status of the fine-tune"""

    accent: Optional[VoiceAccent] = None
    """Catalog accent id from GET /accents (for example `southern-us` or `parisian`).

    Display names are rejected on this API version. The SDK lists the accents it was
    generated with; newer ids from GET /accents are accepted too.
    """
