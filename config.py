"""
Configuration constants for Selenium MCP Server.
"""

from enum import Enum
from typing import Optional
from pydantic import BaseModel


class BrowserType(str, Enum):
    """Supported browser types."""
    CHROME = "chrome"
    EDGE = "edge"


class WaitCondition(str, Enum):
    """Supported wait conditions for elements."""
    PRESENT = "present"
    VISIBLE = "visible"
    CLICKABLE = "clickable"
    INVISIBLE = "invisible"


class BrowserOptions(BaseModel):
    """Browser launch configuration options."""
    browser: BrowserType = BrowserType.CHROME
    headless: bool = False
    window_width: int = 1920
    window_height: int = 1080
    user_agent: Optional[str] = None
    disable_gpu: bool = True
    no_sandbox: bool = True


# Default timeouts in seconds
DEFAULT_TIMEOUT = 10
DEFAULT_POLL_FREQUENCY = 0.5
DEFAULT_PAGE_LOAD_TIMEOUT = 30
DEFAULT_IMPLICIT_WAIT = 0
