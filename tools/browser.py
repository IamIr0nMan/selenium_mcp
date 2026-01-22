"""
Browser management tools for Selenium MCP.
"""

from typing import Optional
from mcp.server.fastmcp import FastMCP

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.config import BrowserType, BrowserOptions


def register_browser_tools(mcp: FastMCP) -> None:
    """Register browser management tools with the MCP server."""
    
    @mcp.tool()
    def start_browser(
        browser: str = "chrome",
        headless: bool = False,
        window_width: int = 1920,
        window_height: int = 1080,
        user_agent: Optional[str] = None,
    ) -> dict:
        """
        Start a new browser session.
        
        Args:
            browser: Browser type - "chrome" or "edge". Defaults to "chrome".
            headless: Run browser in headless mode (no visible window). Defaults to False.
            window_width: Browser window width in pixels. Defaults to 1920.
            window_height: Browser window height in pixels. Defaults to 1080.
            user_agent: Custom user agent string. Uses browser default if not provided.
            
        Returns:
            Dictionary with session status and browser info.
        """
        try:
            browser_type = BrowserType(browser.lower())
        except ValueError:
            return {
                "status": "error",
                "error": f"Unsupported browser: {browser}. Use 'chrome' or 'edge'.",
            }
        
        options = BrowserOptions(
            browser=browser_type,
            headless=headless,
            window_width=window_width,
            window_height=window_height,
            user_agent=user_agent,
        )
        
        session = SessionManager.get_instance()
        
        try:
            session.start(options)
            return {
                "status": "success",
                "message": f"Started {browser} browser session",
                "headless": headless,
                "window_size": f"{window_width}x{window_height}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Failed to start browser: {str(e)}"}
    
    @mcp.tool()
    def close_browser() -> dict:
        """
        Close the current browser session and release resources.
        
        Returns:
            Dictionary with closure status.
        """
        session = SessionManager.get_instance()
        
        if not session.is_active:
            return {
                "status": "warning",
                "message": "No active browser session to close.",
            }
        
        session.close()
        return {
            "status": "success",
            "message": "Browser session closed successfully.",
        }
    
    @mcp.tool()
    def get_browser_info() -> dict:
        """
        Get information about the current browser session.
        
        Returns:
            Dictionary with current URL, page title, window handles, and browser type.
        """
        session = SessionManager.get_instance()
        
        try:
            info = session.get_info()
            return {"status": "success", **info}
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
