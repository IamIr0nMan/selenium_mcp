"""
Selenium MCP Tools - Browser automation tool handlers.
"""

from selenium_mcp.tools.browser import register_browser_tools
from selenium_mcp.tools.navigation import register_navigation_tools
from selenium_mcp.tools.elements import register_element_tools
from selenium_mcp.tools.waits import register_wait_tools
from selenium_mcp.tools.frames import register_frame_tools
from selenium_mcp.tools.cookies import register_cookie_tools
from selenium_mcp.tools.screenshots import register_screenshot_tools
from selenium_mcp.tools.scripting import register_scripting_tools
from selenium_mcp.tools.scrolling import register_scrolling_tools
from selenium_mcp.tools.actions import register_action_tools
from selenium_mcp.tools.alerts import register_alert_tools
from selenium_mcp.tools.keyboard import register_keyboard_tools

__all__ = [
    "register_browser_tools",
    "register_navigation_tools",
    "register_element_tools",
    "register_wait_tools",
    "register_frame_tools",
    "register_cookie_tools",
    "register_screenshot_tools",
    "register_scripting_tools",
    "register_scrolling_tools",
    "register_action_tools",
    "register_alert_tools",
    "register_keyboard_tools",
]
