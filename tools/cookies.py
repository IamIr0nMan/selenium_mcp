"""
Cookie management tools for Selenium MCP.
"""

from typing import Optional
from mcp.server.fastmcp import FastMCP

from selenium_mcp.session_manager import SessionManager


def register_cookie_tools(mcp: FastMCP) -> None:
    """Register cookie management tools with the MCP server."""
    
    @mcp.tool()
    def get_cookies() -> dict:
        """
        Get all cookies for the current domain.
        
        Returns:
            Dictionary with list of cookies.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            cookies = driver.get_cookies()
            
            return {
                "status": "success",
                "cookies": cookies,
                "count": len(cookies),
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Get cookies failed: {str(e)}"}
    
    @mcp.tool()
    def get_cookie(name: str) -> dict:
        """
        Get a specific cookie by name.
        
        Args:
            name: Name of the cookie to retrieve.
            
        Returns:
            Dictionary with cookie data or error if not found.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            cookie = driver.get_cookie(name)
            
            if cookie:
                return {
                    "status": "success",
                    "cookie": cookie,
                }
            else:
                return {
                    "status": "not_found",
                    "error": f"Cookie not found: {name}",
                }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Get cookie failed: {str(e)}"}
    
    @mcp.tool()
    def set_cookie(
        name: str,
        value: str,
        domain: Optional[str] = None,
        path: str = "/",
        secure: bool = False,
        http_only: bool = False,
        expiry: Optional[int] = None,
    ) -> dict:
        """
        Add a cookie to the browser.
        
        Args:
            name: Cookie name.
            value: Cookie value.
            domain: Domain for the cookie. Uses current domain if not specified.
            path: Cookie path. Defaults to "/".
            secure: Whether cookie requires HTTPS. Defaults to False.
            http_only: Whether cookie is HTTP only. Defaults to False.
            expiry: Cookie expiration as Unix timestamp. No expiry if not specified.
            
        Returns:
            Dictionary with set status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            cookie_dict = {
                "name": name,
                "value": value,
                "path": path,
                "secure": secure,
                "httpOnly": http_only,
            }
            
            if domain:
                cookie_dict["domain"] = domain
            
            if expiry:
                cookie_dict["expiry"] = expiry
            
            driver.add_cookie(cookie_dict)
            
            return {
                "status": "success",
                "message": f"Cookie set: {name}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Set cookie failed: {str(e)}"}
    
    @mcp.tool()
    def delete_cookie(name: str) -> dict:
        """
        Delete a specific cookie by name.
        
        Args:
            name: Name of the cookie to delete.
            
        Returns:
            Dictionary with deletion status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.delete_cookie(name)
            
            return {
                "status": "success",
                "message": f"Cookie deleted: {name}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Delete cookie failed: {str(e)}"}
    
    @mcp.tool()
    def delete_all_cookies() -> dict:
        """
        Delete all cookies for the current domain.
        
        Returns:
            Dictionary with deletion status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.delete_all_cookies()
            
            return {
                "status": "success",
                "message": "All cookies deleted",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Delete all cookies failed: {str(e)}"}
