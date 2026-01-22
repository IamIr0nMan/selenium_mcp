"""
Wait strategy tools for Selenium MCP.
"""

import re
from mcp.server.fastmcp import FastMCP

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.locators import parse_locator
from selenium_mcp.config import DEFAULT_TIMEOUT, WaitCondition


def register_wait_tools(mcp: FastMCP) -> None:
    """Register wait strategy tools with the MCP server."""
    
    @mcp.tool()
    def wait_for_element(
        locator: str,
        condition: str = "visible",
        timeout: int = DEFAULT_TIMEOUT,
    ) -> dict:
        """
        Wait for an element to meet a specified condition.
        
        Args:
            locator: Element locator string (see find_element for formats).
            condition: Wait condition - one of:
                - "present" - Element exists in DOM
                - "visible" - Element is visible on page (default)
                - "clickable" - Element is visible and enabled
                - "invisible" - Element is not visible or not present
            timeout: Maximum time to wait in seconds. Defaults to 10.
            
        Returns:
            Dictionary with wait result.
        """
        session = SessionManager.get_instance()
        
        try:
            wait_condition = WaitCondition(condition.lower())
        except ValueError:
            return {
                "status": "error",
                "error": f"Invalid condition: {condition}. Use 'present', 'visible', 'clickable', or 'invisible'.",
            }
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            wait = WebDriverWait(driver, timeout)
            
            if wait_condition == WaitCondition.PRESENT:
                wait.until(EC.presence_of_element_located((by, value)))
            elif wait_condition == WaitCondition.VISIBLE:
                wait.until(EC.visibility_of_element_located((by, value)))
            elif wait_condition == WaitCondition.CLICKABLE:
                wait.until(EC.element_to_be_clickable((by, value)))
            elif wait_condition == WaitCondition.INVISIBLE:
                wait.until(EC.invisibility_of_element_located((by, value)))
            
            return {
                "status": "success",
                "message": f"Element met condition '{condition}' within {timeout}s",
                "locator": locator,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except TimeoutException:
            return {
                "status": "timeout",
                "error": f"Element did not meet condition '{condition}' within {timeout}s",
                "locator": locator,
            }
        except Exception as e:
            return {"status": "error", "error": f"Wait failed: {str(e)}"}
    
    @mcp.tool()
    def wait_for_page_load(timeout: int = DEFAULT_TIMEOUT) -> dict:
        """
        Wait for the page to fully load (document.readyState === 'complete').
        
        Args:
            timeout: Maximum time to wait in seconds. Defaults to 10.
            
        Returns:
            Dictionary with wait result.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            wait = WebDriverWait(driver, timeout)
            
            wait.until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
            
            return {
                "status": "success",
                "message": "Page loaded completely",
                "url": driver.current_url,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except TimeoutException:
            return {
                "status": "timeout",
                "error": f"Page did not load within {timeout}s",
            }
        except Exception as e:
            return {"status": "error", "error": f"Wait for page load failed: {str(e)}"}
    
    @mcp.tool()
    def wait_for_url(
        pattern: str,
        timeout: int = DEFAULT_TIMEOUT,
        is_regex: bool = False,
    ) -> dict:
        """
        Wait for the URL to match a pattern.
        
        Args:
            pattern: URL pattern to match. Can be exact URL, substring, or regex.
            timeout: Maximum time to wait in seconds. Defaults to 10.
            is_regex: Whether to treat pattern as a regular expression. Defaults to False.
            
        Returns:
            Dictionary with wait result and final URL.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            wait = WebDriverWait(driver, timeout)
            
            if is_regex:
                compiled_pattern = re.compile(pattern)
                wait.until(lambda d: compiled_pattern.search(d.current_url))
            else:
                wait.until(EC.url_contains(pattern))
            
            return {
                "status": "success",
                "message": f"URL matched pattern: {pattern}",
                "url": driver.current_url,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except TimeoutException:
            return {
                "status": "timeout",
                "error": f"URL did not match pattern '{pattern}' within {timeout}s",
                "current_url": driver.current_url if session.is_active else "unknown",
            }
        except Exception as e:
            return {"status": "error", "error": f"Wait for URL failed: {str(e)}"}
    
    @mcp.tool()
    def wait_for_text(
        locator: str,
        text: str,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> dict:
        """
        Wait for an element to contain specific text.
        
        Args:
            locator: Element locator string (see find_element for formats).
            text: Text to wait for (can be substring).
            timeout: Maximum time to wait in seconds. Defaults to 10.
            
        Returns:
            Dictionary with wait result.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            wait = WebDriverWait(driver, timeout)
            
            wait.until(EC.text_to_be_present_in_element((by, value), text))
            
            return {
                "status": "success",
                "message": f"Element contains text: {text}",
                "locator": locator,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except TimeoutException:
            return {
                "status": "timeout",
                "error": f"Element did not contain text '{text}' within {timeout}s",
                "locator": locator,
            }
        except Exception as e:
            return {"status": "error", "error": f"Wait for text failed: {str(e)}"}
