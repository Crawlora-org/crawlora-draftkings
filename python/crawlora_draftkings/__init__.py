"""Typed DraftKings client for the Crawlora hosted API."""

from .platform import DraftKingsClient, AsyncDraftKingsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = DraftKingsClient
AsyncClient = AsyncDraftKingsClient
__version__ = '0.2.0'
DISPLAY_NAME = 'DraftKings'
PLATFORM = 'draftkings'
CONTRACT_REVISION = 'sha256:014229576ba3c74751e3381478fb8da30081cd0d1c514894b0ca83eb56dc23bc'

__all__ = [
    "DraftKingsClient", "AsyncDraftKingsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
