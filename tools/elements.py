"""
Element interaction tools for Selenium MCP.
"""

from typing import Optional
from mcp.server.fastmcp import FastMCP

from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    ElementNotInteractableException,
)

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.locators import parse_locator


def _element_to_dict(element: WebElement) -> dict:
    """Convert a WebElement to a dictionary representation."""
    return {
        "tag_name": element.tag_name,
        "text": element.text,
        "is_displayed": element.is_displayed(),
        "is_enabled": element.is_enabled(),
        "is_selected": element.is_selected(),
        "location": element.location,
        "size": element.size,
    }


def register_element_tools(mcp: FastMCP) -> None:
    """Register element interaction tools with the MCP server."""
    
    @mcp.tool()
    def find_element(locator: str) -> dict:
        """
        Find a single element on the page.
        
        Args:
            locator: Element locator string. Supported formats:
                - "css:selector" - CSS selector (e.g., "css:button.submit")
                - "xpath://path" - XPath (e.g., "xpath://div[@id='main']")
                - "id:element_id" - By ID (e.g., "id:username")
                - "name:element_name" - By name attribute (e.g., "name:email")
                - "class:class_name" - By class name
                - "tag:tag_name" - By tag name
                - "link:text" - By link text
                - Plain string defaults to CSS selector
                
        Returns:
            Dictionary with element information or error.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            return {
                "status": "success",
                "found": True,
                "element": _element_to_dict(element),
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {
                "status": "success",
                "found": False,
                "message": f"No element found with locator: {locator}",
            }
        except Exception as e:
            return {"status": "error", "error": f"Find element failed: {str(e)}"}
    
    @mcp.tool()
    def find_elements(locator: str) -> dict:
        """
        Find all elements matching the locator on the page.
        
        Args:
            locator: Element locator string (see find_element for formats).
                
        Returns:
            Dictionary with list of found elements or error.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            elements = driver.find_elements(by, value)
            
            return {
                "status": "success",
                "count": len(elements),
                "elements": [_element_to_dict(el) for el in elements],
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Find elements failed: {str(e)}"}
    
    @mcp.tool()
    def click(locator: str) -> dict:
        """
        Click on an element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with click status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            element.click()
            
            return {
                "status": "success",
                "message": f"Clicked element: {locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except ElementNotInteractableException:
            return {"status": "error", "error": f"Element not interactable: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Click failed: {str(e)}"}
    
    @mcp.tool()
    def type_text(locator: str, text: str, clear_first: bool = True) -> dict:
        """
        Type text into an input element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            text: Text to type into the element.
            clear_first: Whether to clear the field before typing. Defaults to True.
            
        Returns:
            Dictionary with typing status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            if clear_first:
                element.clear()
            
            element.send_keys(text)
            
            return {
                "status": "success",
                "message": f"Typed text into element: {locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except ElementNotInteractableException:
            return {"status": "error", "error": f"Element not interactable: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Type text failed: {str(e)}"}
    
    @mcp.tool()
    def clear(locator: str) -> dict:
        """
        Clear the contents of an input element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with clear status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            element.clear()
            
            return {
                "status": "success",
                "message": f"Cleared element: {locator}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Clear failed: {str(e)}"}
    
    @mcp.tool()
    def get_text(locator: str) -> dict:
        """
        Get the text content of an element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with element text or error.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            return {
                "status": "success",
                "text": element.text,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except StaleElementReferenceException:
            return {"status": "error", "error": "Element is stale (page may have changed)"}
        except Exception as e:
            return {"status": "error", "error": f"Get text failed: {str(e)}"}
    
    @mcp.tool()
    def get_attribute(locator: str, attribute: str) -> dict:
        """
        Get an attribute value from an element.
        
        Args:
            locator: Element locator string (see find_element for formats).
            attribute: Name of the attribute to retrieve (e.g., "href", "value", "class").
            
        Returns:
            Dictionary with attribute value or error.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            attr_value = element.get_attribute(attribute)
            
            return {
                "status": "success",
                "attribute": attribute,
                "value": attr_value,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Get attribute failed: {str(e)}"}
    
    @mcp.tool()
    def is_visible(locator: str) -> dict:
        """
        Check if an element is visible on the page.
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with visibility status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            return {
                "status": "success",
                "visible": element.is_displayed(),
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {
                "status": "success",
                "visible": False,
                "message": "Element not found",
            }
        except Exception as e:
            return {"status": "error", "error": f"Is visible check failed: {str(e)}"}
    
    @mcp.tool()
    def is_enabled(locator: str) -> dict:
        """
        Check if an element is enabled (not disabled).
        
        Args:
            locator: Element locator string (see find_element for formats).
            
        Returns:
            Dictionary with enabled status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            by, value = parse_locator(locator)
            element = driver.find_element(by, value)
            
            return {
                "status": "success",
                "enabled": element.is_enabled(),
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Is enabled check failed: {str(e)}"}
