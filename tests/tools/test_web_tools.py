import pytest
from crewai_custom_tools import PerplexitySearchTool
from crewai_tools import (
    ScrapeWebsiteTool,
)

from epic_news.tools.scraper_factory import get_scraper
from epic_news.tools.web_tools import (
    get_news_tools,
    get_scrape_tools,
    get_search_tools,
)


@pytest.fixture(autouse=True)
def _perplexity_key(monkeypatch):
    monkeypatch.setenv("PERPLEXITY_API_KEY", "test-key")


def test_get_search_tools():
    tools = get_search_tools()
    assert len(tools) == 1
    assert isinstance(tools[0], PerplexitySearchTool)


def test_get_news_tools():
    tools = get_news_tools()
    assert len(tools) == 1
    assert isinstance(tools[0], PerplexitySearchTool)


def test_get_scrape_tools():
    tools = get_scrape_tools()
    assert len(tools) == 2  # Primary scraper (factory) + ScrapeWebsiteTool
    assert isinstance(tools[0], type(get_scraper()))  # Primary tool from factory
    assert isinstance(tools[1], ScrapeWebsiteTool)  # Backup tool
