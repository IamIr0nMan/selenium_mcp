"""
Selenium MCP Server - Main entry point.

This server exposes Selenium WebDriver functionality as MCP tools,
allowing AI agents in code editors to automate browser interactions.
"""

import sys
import atexit
from mcp.server.fastmcp import FastMCP

from selenium_mcp.session_manager import SessionManager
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

# Create the MCP server instance
mcp = FastMCP(
    name="selenium-mcp",
    instructions="Selenium WebDriver automation for AI agents. "
                 "Enables browser control, element interaction, and web automation.",
)


def cleanup():
    """Cleanup function to ensure browser is closed on exit."""
    session = SessionManager.get_instance()
    if session.is_active:
        session.close()


# Register cleanup handler
atexit.register(cleanup)


def register_all_tools():
    """Register all tool modules with the MCP server."""
    register_browser_tools(mcp)
    register_navigation_tools(mcp)
    register_element_tools(mcp)
    register_wait_tools(mcp)
    register_frame_tools(mcp)
    register_cookie_tools(mcp)
    register_screenshot_tools(mcp)
    register_scripting_tools(mcp)
    register_scrolling_tools(mcp)
    register_action_tools(mcp)
    register_alert_tools(mcp)
    register_keyboard_tools(mcp)


def main():
    """Main entry point for the MCP server."""
    # Register all tools
    register_all_tools()
    
    # Run the server
    mcp.run()


if __name__ == "__main__":
    main()
