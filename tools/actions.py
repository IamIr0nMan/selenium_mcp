"""
Advanced interaction tools for Selenium MCP.
"""

from mcp.server.fastmcp import FastMCP

from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import (
    NoSuchElementException,
    MoveTargetOutOfBoundsException,
)

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.locators import parse_locator


def register_action_tools(mcp: FastMCP) -> None:
    """Register advanced interaction tools with the MCP server."""
    
    @mcp.tool()
    def hover(locator: str) -> dict:
        """
        Move the mouse to hover over an element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with hover status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            actions = ActionChains(driver)
            actions.move_to_element(element).perform()
            
            return {
                "status": "success",
                "message": f"Hovered over element: {locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except MoveTargetOutOfBoundsException:
            return {"status": "error", "error": f"Element out of bounds: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Hover failed: {str(e)}"}
    
    @mcp.tool()
    def drag_and_drop(source_locator: str, target_locator: str) -> dict:
        """
        Drag an element and drop it onto a target element.
        
        Args:
            source_locator: Locator for the element to drag.
            target_locator: Locator for the drop target element.
            
        Returns:
            Dictionary with drag and drop status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            source_by, source_value = parse_locator(source_locator)
            source_element = driver.find_element(source_by, source_value)
            
            target_by, target_value = parse_locator(target_locator)
            target_element = driver.find_element(target_by, target_value)
            
            actions = ActionChains(driver)
            actions.drag_and_drop(source_element, target_element).perform()
            
            return {
                "status": "success",
                "message": f"Dragged {source_locator} to {target_locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException as e:
            return {"status": "error", "error": f"Element not found: {str(e)}"}
        except Exception as e:
            return {"status": "error", "error": f"Drag and drop failed: {str(e)}"}
    
    @mcp.tool()
    def double_click(locator: str) -> dict:
        """
        Double-click on an element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with double-click status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            actions = ActionChains(driver)
            actions.double_click(element).perform()
            
            return {
                "status": "success",
                "message": f"Double-clicked element: {locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Double-click failed: {str(e)}"}
    
    @mcp.tool()
    def right_click(locator: str) -> dict:
        """
        Right-click (context menu click) on an element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with right-click status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            actions = ActionChains(driver)
            actions.context_click(element).perform()
            
            return {
                "status": "success",
                "message": f"Right-clicked element: {locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Right-click failed: {str(e)}"}
