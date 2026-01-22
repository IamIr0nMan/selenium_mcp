"""
Navigation tools for Selenium MCP.
"""

from mcp.server.fastmcp import FastMCP

from selenium_mcp.session_manager import SessionManager


def register_navigation_tools(mcp: FastMCP) -> None:
    """Register navigation tools with the MCP server."""
    
    @mcp.tool()
    def navigate(url: str) -> dict:
        """
        Navigate the browser to a specified URL.
        
        Args:
            url: The URL to navigate to. Should include protocol (http:// or https://).
            
        Returns:
            Dictionary with navigation status and final URL.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.get(url)
            return {
                "status": "success",
                "url": driver.current_url,
                "title": driver.title,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Navigation failed: {str(e)}"}
    
    @mcp.tool()
    def refresh() -> dict:
        """
        Refresh the current page.
        
        Returns:
            Dictionary with refresh status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.refresh()
            return {
                "status": "success",
                "message": "Page refreshed",
                "url": driver.current_url,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Refresh failed: {str(e)}"}
    
    @mcp.tool()
    def go_back() -> dict:
        """
        Navigate back in browser history.
        
        Returns:
            Dictionary with navigation status and current URL after going back.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.back()
            return {
                "status": "success",
                "message": "Navigated back",
                "url": driver.current_url,
                "title": driver.title,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Go back failed: {str(e)}"}
    
    @mcp.tool()
    def go_forward() -> dict:
        """
        Navigate forward in browser history.
        
        Returns:
            Dictionary with navigation status and current URL after going forward.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.forward()
            return {
                "status": "success",
                "message": "Navigated forward",
                "url": driver.current_url,
                "title": driver.title,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Go forward failed: {str(e)}"}
