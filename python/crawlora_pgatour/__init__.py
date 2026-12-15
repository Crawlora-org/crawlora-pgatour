"""Typed PGA TOUR client for the Crawlora hosted API."""

from .platform import PGATourClient, AsyncPGATourClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PGATourClient
AsyncClient = AsyncPGATourClient
__version__ = '0.1.0'
DISPLAY_NAME = 'PGA TOUR'
PLATFORM = 'pgatour'
CONTRACT_REVISION = 'sha256:9a54cd8faaed7e4f42ad836b24d7ed014c35312d053cf848b0bcb1cc0e0829a8'

__all__ = [
    "PGATourClient", "AsyncPGATourClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
