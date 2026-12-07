"""
Web tools for epic_news crews.

This module provides functions to get various web-based research tools
for use by the epic_news crews.
"""

from crewai_custom_tools import PerplexitySearchTool

from epic_news.tools.capped_scrape_tool import CappedScrapeWebsiteTool


def get_search_tools():
    """
    Get web search tools.

    Returns:
        list: A list of web search tool instances.
    """
    return [
        PerplexitySearchTool(),
    ]


def get_news_tools():
    """
    Get news search tools.

    Returns:
        list: A list of news search tool instances.
    """
    return [
        PerplexitySearchTool(),
    ]


def get_scrape_tools():
    """
    Get web scraping tools.

    Returns:
        list: A list of web scraping tool instances.
    """
    from epic_news.tools.scraper_factory import get_scraper

    return [
        get_scraper(),  # Primary scraping tool - selected via WEB_SCRAPER_PROVIDER
        CappedScrapeWebsiteTool(),  # Backup scraper from crewai_tools
    ]
