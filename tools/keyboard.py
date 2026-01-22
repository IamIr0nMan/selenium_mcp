"""
Keyboard event tools for Selenium MCP.
"""

from typing import Optional
from mcp.server.fastmcp import FastMCP

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException

from selenium_mcp.session_manager import SessionManager
from selenium_mcp.locators import parse_locator


# Map string key names to Selenium Keys constants
KEY_MAP = {
    # Modifier keys
    "CONTROL": Keys.CONTROL,
    "CTRL": Keys.CONTROL,
    "ALT": Keys.ALT,
    "SHIFT": Keys.SHIFT,
    "COMMAND": Keys.COMMAND,
    "CMD": Keys.COMMAND,
    "META": Keys.META,
    
    # Navigation keys
    "ENTER": Keys.ENTER,
    "RETURN": Keys.RETURN,
    "TAB": Keys.TAB,
    "ESCAPE": Keys.ESCAPE,
    "ESC": Keys.ESCAPE,
    "SPACE": Keys.SPACE,
    "BACKSPACE": Keys.BACKSPACE,
    "DELETE": Keys.DELETE,
    
    # Arrow keys
    "ARROW_UP": Keys.ARROW_UP,
    "ARROW_DOWN": Keys.ARROW_DOWN,
    "ARROW_LEFT": Keys.ARROW_LEFT,
    "ARROW_RIGHT": Keys.ARROW_RIGHT,
    "UP": Keys.ARROW_UP,
    "DOWN": Keys.ARROW_DOWN,
    "LEFT": Keys.ARROW_LEFT,
    "RIGHT": Keys.ARROW_RIGHT,
    
    # Page navigation
    "PAGE_UP": Keys.PAGE_UP,
    "PAGE_DOWN": Keys.PAGE_DOWN,
    "HOME": Keys.HOME,
    "END": Keys.END,
    "INSERT": Keys.INSERT,
    
    # Function keys
    "F1": Keys.F1,
    "F2": Keys.F2,
    "F3": Keys.F3,
    "F4": Keys.F4,
    "F5": Keys.F5,
    "F6": Keys.F6,
    "F7": Keys.F7,
    "F8": Keys.F8,
    "F9": Keys.F9,
    "F10": Keys.F10,
    "F11": Keys.F11,
    "F12": Keys.F12,
    
    # Other
    "NULL": Keys.NULL,
    "CANCEL": Keys.CANCEL,
    "HELP": Keys.HELP,
    "PAUSE": Keys.PAUSE,
    "CLEAR": Keys.CLEAR,
    "NUMPAD0": Keys.NUMPAD0,
    "NUMPAD1": Keys.NUMPAD1,
    "NUMPAD2": Keys.NUMPAD2,
    "NUMPAD3": Keys.NUMPAD3,
    "NUMPAD4": Keys.NUMPAD4,
    "NUMPAD5": Keys.NUMPAD5,
    "NUMPAD6": Keys.NUMPAD6,
    "NUMPAD7": Keys.NUMPAD7,
    "NUMPAD8": Keys.NUMPAD8,
    "NUMPAD9": Keys.NUMPAD9,
    "ADD": Keys.ADD,
    "SUBTRACT": Keys.SUBTRACT,
    "MULTIPLY": Keys.MULTIPLY,
    "DIVIDE": Keys.DIVIDE,
    "DECIMAL": Keys.DECIMAL,
    "SEPARATOR": Keys.SEPARATOR,
    "EQUALS": Keys.EQUALS,
    "SEMICOLON": Keys.SEMICOLON,
}


def _get_key(key_name: str):
    """
    Get the Selenium Key constant for a key name.
    
    Args:
        key_name: Name of the key (case-insensitive)
        
    Returns:
        Selenium Keys constant or the original string for regular characters
    """
    upper_key = key_name.upper()
    if upper_key in KEY_MAP:
        return KEY_MAP[upper_key]
    # Return as-is for regular characters (a, b, 1, 2, etc.)
    return key_name


def register_keyboard_tools(mcp: FastMCP) -> None:
    """Register keyboard event tools with the MCP server."""
    
    @mcp.tool()
    def press_key(key: str, locator: Optional[str] = None) -> dict:
        """
        Press a keyboard key.
        
        Args:
            key: Key to press. Supported special keys:
                - Navigation: ENTER, TAB, ESCAPE, SPACE, BACKSPACE, DELETE
                - Arrows: ARROW_UP, ARROW_DOWN, ARROW_LEFT, ARROW_RIGHT (or UP, DOWN, LEFT, RIGHT)
                - Page: PAGE_UP, PAGE_DOWN, HOME, END
                - Function: F1-F12
                - Modifiers: CONTROL, ALT, SHIFT, COMMAND (for standalone press)
                - Regular characters can also be sent (a, b, 1, 2, etc.)
            locator: Optional element locator. If provided, focuses the element first.
                If not provided, sends key to the active element.
            
        Returns:
            Dictionary with key press status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            actions = ActionChains(driver)
            
            # Get the key constant
            key_value = _get_key(key)
            
            if locator:
                # Focus element first, then send key
                by, value = parse_locator(locator)
                element = driver.find_element(by, value)
                element.send_keys(key_value)
            else:
                # Send to active element
                actions.send_keys(key_value).perform()
            
            return {
                "status": "success",
                "message": f"Pressed key: {key}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Key press failed: {str(e)}"}
    
    @mcp.tool()
    def key_combination(keys: str, locator: Optional[str] = None) -> dict:
        """
        Press a key combination (e.g., Ctrl+C, Cmd+V).
        
        Args:
            keys: Key combination using + as separator.
                Examples: "CONTROL+C", "COMMAND+V", "ALT+TAB", "CONTROL+SHIFT+T"
                Supported modifier keys: CONTROL (CTRL), ALT, SHIFT, COMMAND (CMD), META
            locator: Optional element locator. If provided, focuses the element first.
                If not provided, sends keys to the active element.
            
        Returns:
            Dictionary with key combination status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            
            # Parse the key combination
            key_parts = [k.strip() for k in keys.split("+")]
            if len(key_parts) < 2:
                return {
                    "status": "error",
                    "error": "Key combination must have at least 2 keys separated by +",
                }
            
            # Convert to Selenium key values
            key_values = [_get_key(k) for k in key_parts]
            
            actions = ActionChains(driver)
            
            if locator:
                # Focus element first
                by, value = parse_locator(locator)
                element = driver.find_element(by, value)
                element.click()
            
            # Hold down modifier keys, press the last key, then release
            # Modifiers are all keys except the last one
            modifiers = key_values[:-1]
            final_key = key_values[-1]
            
            # Press and hold modifiers
            for modifier in modifiers:
                actions.key_down(modifier)
            
            # Press the final key
            actions.send_keys(final_key)
            
            # Release modifiers in reverse order
            for modifier in reversed(modifiers):
                actions.key_up(modifier)
            
            actions.perform()
            
            return {
                "status": "success",
                "message": f"Pressed key combination: {keys}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoSuchElementException:
            return {"status": "error", "error": f"Element not found: {locator}"}
        except Exception as e:
            return {"status": "error", "error": f"Key combination failed: {str(e)}"}
