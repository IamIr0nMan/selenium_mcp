"""
Frame and window management tools for Selenium MCP.
"""

from typing import Optional, Union
from mcp.server.fastmcp import FastMCP

from selenium.common.exceptions import NoSuchFrameException, NoSuchWindowException

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.locators import parse_locator


def register_frame_tools(mcp: FastMCP) -> None:
    """Register frame and window management tools with the MCP server."""
    
    @mcp.tool()
    def switch_to_frame(frame: str) -> dict:
        """
        Switch to an iframe/frame within the page.
        
        Args:
            frame: Frame identifier. Can be:
                - Integer as string (e.g., "0") - Frame index
                - Frame name or ID (e.g., "myframe")
                - Element locator (e.g., "css:iframe.content")
            
        Returns:
            Dictionary with switch status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            # Try as index first
            if frame.isdigit():
                driver.switch_to.frame(int(frame))
                return {
                    "status": "success",
                    "message": f"Switched to frame by index: {frame}",
                }
            
            # Try as name/id
            try:
                driver.switch_to.frame(frame)
                return {
                    "status": "success",
                    "message": f"Switched to frame by name/id: {frame}",
                }
            except NoSuchFrameException:
                pass
            
            # Try as element locator
            by, value = parse_locator(frame)
            element = driver.find_element(by, value)
            driver.switch_to.frame(element)
            
            return {
                "status": "success",
                "message": f"Switched to frame by locator: {frame}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchFrameException:
            return {"status": "error", "error": f"Frame not found: {frame}"}
        except Exception as e:
            return {"status": "error", "error": f"Switch to frame failed: {str(e)}"}
    
    @mcp.tool()
    def switch_to_default_content() -> dict:
        """
        Switch back to the main document from an iframe/frame.
        
        Returns:
            Dictionary with switch status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.switch_to.default_content()
            
            return {
                "status": "success",
                "message": "Switched to main document",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Switch to default content failed: {str(e)}"}
    
    @mcp.tool()
    def switch_to_parent_frame() -> dict:
        """
        Switch to the parent frame of the current frame.
        
        Returns:
            Dictionary with switch status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.switch_to.parent_frame()
            
            return {
                "status": "success",
                "message": "Switched to parent frame",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Switch to parent frame failed: {str(e)}"}
    
    @mcp.tool()
    def get_window_handles() -> dict:
        """
        Get all window/tab handles.
        
        Returns:
            Dictionary with list of window handles and current handle.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            return {
                "status": "success",
                "current_handle": driver.current_window_handle,
                "handles": driver.window_handles,
                "count": len(driver.window_handles),
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Get window handles failed: {str(e)}"}
    
    @mcp.tool()
    def switch_to_window(handle: str) -> dict:
        """
        Switch to a specific window/tab by its handle.
        
        Args:
            handle: Window handle string. Use get_window_handles() to get available handles.
            
        Returns:
            Dictionary with switch status and new window info.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            driver.switch_to.window(handle)
            
            return {
                "status": "success",
                "message": f"Switched to window: {handle}",
                "url": driver.current_url,
                "title": driver.title,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchWindowException:
            return {"status": "error", "error": f"Window not found: {handle}"}
        except Exception as e:
            return {"status": "error", "error": f"Switch to window failed: {str(e)}"}
    
    @mcp.tool()
    def switch_to_new_window(window_type: str = "tab") -> dict:
        """
        Open and switch to a new window or tab.
        
        Args:
            window_type: Type of window to open - "tab" or "window". Defaults to "tab".
            
        Returns:
            Dictionary with new window handle and info.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            if window_type.lower() == "window":
                driver.switch_to.new_window("window")
            else:
                driver.switch_to.new_window("tab")
            
            return {
                "status": "success",
                "message": f"Opened new {window_type}",
                "handle": driver.current_window_handle,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Open new window failed: {str(e)}"}
    
    @mcp.tool()
    def close_window() -> dict:
        """
        Close the current window/tab. Switches to another window if available.
        
        Returns:
            Dictionary with close status and remaining windows info.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            handles_before = driver.window_handles
            driver.close()
            
            handles_after = driver.window_handles
            
            if handles_after:
                # Switch to the first remaining window
                driver.switch_to.window(handles_after[0])
                return {
                    "status": "success",
                    "message": "Window closed, switched to another window",
                    "remaining_windows": len(handles_after),
                    "current_handle": driver.current_window_handle,
                }
            else:
                return {
                    "status": "success",
                    "message": "Last window closed",
                    "remaining_windows": 0,
                }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Close window failed: {str(e)}"}
