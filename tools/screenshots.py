"""
Screenshot and page content tools for Selenium MCP.
"""

from typing import Optional
from mcp.server.fastmcp import FastMCP

from selenium.common.exceptions import NoSuchElementException

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.locators import parse_locator


def register_screenshot_tools(mcp: FastMCP) -> None:
    """Register screenshot and page content tools with the MCP server."""
    
    @mcp.tool()
    def take_screenshot(
        element_locator: Optional[str] = None,
        save_path: Optional[str] = None,
    ) -> dict:
        """
        Take a screenshot of the page or a specific element.
        
        Args:
            element_locator: Optional element locator to screenshot just that element.
                If not provided, captures the entire page.
            save_path: Optional file path to save the screenshot.
                If not provided, returns base64-encoded PNG.
            
        Returns:
            Dictionary with screenshot data (base64) or save confirmation.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            if element_locator:
                # Screenshot specific element
                by, value = parse_locator(element_locator)
                element = driver.find_element(by, value)
                
                if save_path:
                    element.screenshot(save_path)
                    return {
                        "status": "success",
                        "message": f"Element screenshot saved to: {save_path}",
                        "locator": element_locator,
                    }
                else:
                    screenshot_base64 = element.screenshot_as_base64
                    return {
                        "status": "success",
                        "screenshot": screenshot_base64,
                        "format": "base64_png",
                        "locator": element_locator,
                    }
            else:
                # Screenshot entire page
                if save_path:
                    driver.save_screenshot(save_path)
                    return {
                        "status": "success",
                        "message": f"Page screenshot saved to: {save_path}",
                    }
                else:
                    screenshot_base64 = driver.get_screenshot_as_base64()
                    return {
                        "status": "success",
                        "screenshot": screenshot_base64,
                        "format": "base64_png",
                    }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {element_locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Screenshot failed: {str(e)}"}
    
    @mcp.tool()
    def get_page_source() -> dict:
        """
        Get the full HTML source of the current page.
        
        Returns:
            Dictionary with page HTML source.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            return {
                "status": "success",
                "html": driver.page_source,
                "url": driver.current_url,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Get page source failed: {str(e)}"}
