"""
Page scrolling tools for Selenium MCP.
"""

from mcp.server.fastmcp import FastMCP

from selenium.common.exceptions import NoSuchElementException

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.locators import parse_locator


def register_scrolling_tools(mcp: FastMCP) -> None:
    """Register page scrolling tools with the MCP server."""
    
    @mcp.tool()
    def scroll_to(x: int = 0, y: int = 0) -> dict:
        """
        Scroll the page to specific coordinates.
        
        Args:
            x: Horizontal scroll position in pixels. Defaults to 0.
            y: Vertical scroll position in pixels. Defaults to 0.
            
        Returns:
            Dictionary with scroll status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.execute_script(f"window.scrollTo({x}, {y})")
            
            return {
                "status": "success",
                "message": f"Scrolled to ({x}, {y})",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Scroll failed: {str(e)}"}
    
    @mcp.tool()
    def scroll_to_element(locator: str) -> dict:
        """
        Scroll an element into view.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with scroll status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
            
            return {
                "status": "success",
                "message": f"Scrolled to element: {locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Scroll to element failed: {str(e)}"}
    
    @mcp.tool()
    def scroll_by(x: int = 0, y: int = 0) -> dict:
        """
        Scroll the page by a relative amount.
        
        Args:
            x: Horizontal scroll amount in pixels. Defaults to 0.
            y: Vertical scroll amount in pixels. Defaults to 0.
                Positive scrolls down/right, negative scrolls up/left.
            
        Returns:
            Dictionary with scroll status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.execute_script(f"window.scrollBy({x}, {y})")
            
            return {
                "status": "success",
                "message": f"Scrolled by ({x}, {y})",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Scroll by failed: {str(e)}"}
