"""
Locator utilities for Selenium element finding.
"""

from selenium.webdriver.common.by import By


def parse_locator(locator: str) -> tuple[By, str]:
    """
    Parse a locator string into Selenium By type and value.
    
    Supported formats:
    - "css:selector" -> (By.CSS_SELECTOR, "selector")
    - "xpath://path" -> (By.XPATH, "//path")
    - "id:element_id" -> (By.ID, "element_id")
    - "name:element_name" -> (By.NAME, "element_name")
    - "class:class_name" -> (By.CLASS_NAME, "class_name")
    - "tag:tag_name" -> (By.TAG_NAME, "tag_name")
    - "link:text" -> (By.LINK_TEXT, "text")
    - "partial_link:text" -> (By.PARTIAL_LINK_TEXT, "text")
    - Plain string defaults to CSS selector
    
    Args:
        locator: Locator string with optional strategy prefix
        
    Returns:
        Tuple of (By type, locator value)
    """
    strategy_map = {
        "css": By.CSS_SELECTOR,
        "xpath": By.XPATH,
        "id": By.ID,
        "name": By.NAME,
        "class": By.CLASS_NAME,
        "tag": By.TAG_NAME,
        "link": By.LINK_TEXT,
        "partial_link": By.PARTIAL_LINK_TEXT,
    }
    
    # Check for strategy prefix
    if ":" in locator:
        prefix, _, value = locator.partition(":")
        prefix_lower = prefix.lower()
        
        if prefix_lower in strategy_map:
            return strategy_map[prefix_lower], value
    
    # Default to CSS selector
    return By.CSS_SELECTOR, locator
