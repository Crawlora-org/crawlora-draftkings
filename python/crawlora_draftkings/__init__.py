"""Typed DraftKings client for the Crawlora hosted API."""

from .platform import DraftKingsClient, AsyncDraftKingsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = DraftKingsClient
AsyncClient = AsyncDraftKingsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'DraftKings'
PLATFORM = 'draftkings'
CONTRACT_REVISION = 'sha256:f4817e7899b56fc4f7df76f94381f3230c79e929106b25556127c474c0ae5e14'

__all__ = [
    "DraftKingsClient", "AsyncDraftKingsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
