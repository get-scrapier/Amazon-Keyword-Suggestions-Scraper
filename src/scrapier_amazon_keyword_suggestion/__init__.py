"""Official Python client for the Scrapier ``amazon-keyword-suggestion`` endpoint.

Get Amazon's own search suggestions for a seed keyword.

Returns Amazon's autocomplete suggestions for a seed keyword -- what
Amazon itself proposes as people type, which is the closest thing to
Amazon search-volume data that is publicly visible.

::

    from scrapier_amazon_keyword_suggestion import AmazonKeywordSuggestion

    client = AmazonKeywordSuggestion(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    result = client.keyword_suggestion("usb-c")
    for phrase in result["suggestions"]:
        print(phrase)

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncAmazonKeywordSuggestion` is the same surface, awaited.

One package per endpoint: this one wraps ``amazon-keyword-suggestion``
and nothing else. See the README for the other Scrapier endpoint
packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY, LOCATION_VALUES
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncAmazonKeywordSuggestion
from .client import AmazonKeywordSuggestion
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "AmazonKeywordSuggestion",
    "AsyncAmazonKeywordSuggestion",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
    "LOCATION_VALUES",
]
