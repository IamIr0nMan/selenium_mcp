"""
Session Manager for Selenium WebDriver lifecycle management.
"""

from typing import Optional
import atexit

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.remote.webdriver import WebDriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from selenium_mcp.config import BrowserType, BrowserOptions, DEFAULT_PAGE_LOAD_TIMEOUT


class SessionManager:
    """
    Singleton manager for Selenium WebDriver sessions.
    
    Handles browser lifecycle including initialization, access, and cleanup.
    Ensures only one browser instance is active at a time.
    """
    
    _instance: Optional["SessionManager"] = None
    _driver: Optional[WebDriver] = None
    _options: Optional[BrowserOptions] = None
    
    def __new__(cls) -> "SessionManager":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            atexit.register(cls._cleanup_on_exit)
        return cls._instance
    
    @classmethod
    def get_instance(cls) -> "SessionManager":
        """Get the singleton SessionManager instance."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    @classmethod
    def _cleanup_on_exit(cls) -> None:
        """Cleanup handler called on program exit."""
        if cls._instance is not None:
            cls._instance.close()
    
    @property
    def driver(self) -> WebDriver:
        """
        Get the current WebDriver instance.
        
        Raises:
            RuntimeError: If no browser session is active.
        """
        if self._driver is None:
            raise RuntimeError(
                "No browser session is active. Call start_browser() first."
            )
        return self._driver
    
    @property
    def is_active(self) -> bool:
        """Check if a browser session is currently active."""
        return self._driver is not None
    
    def start(self, options: Optional[BrowserOptions] = None) -> WebDriver:
        """
        Start a new browser session.
        
        Args:
            options: Browser configuration options. Uses defaults if not provided.
            
        Returns:
            The WebDriver instance.
            
        Raises:
            RuntimeError: If a session is already active.
        """
        if self._driver is not None:
            raise RuntimeError(
                "A browser session is already active. Close it first with close_browser()."
            )
        
        self._options = options or BrowserOptions()
        
        if self._options.browser == BrowserType.CHROME:
            self._driver = self._create_chrome_driver()
        elif self._options.browser == BrowserType.EDGE:
            self._driver = self._create_edge_driver()
        else:
            raise ValueError(f"Unsupported browser type: {self._options.browser}")
        
        # Set timeouts
        self._driver.set_page_load_timeout(DEFAULT_PAGE_LOAD_TIMEOUT)
        
        return self._driver
    
    def _create_chrome_driver(self) -> WebDriver:
        """Create and configure a Chrome WebDriver instance."""
        chrome_options = ChromeOptions()
        
        if self._options.headless:
            chrome_options.add_argument("--headless=new")
        
        if self._options.disable_gpu:
            chrome_options.add_argument("--disable-gpu")
        
        if self._options.no_sandbox:
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
        
        chrome_options.add_argument(
            f"--window-size={self._options.window_width},{self._options.window_height}"
        )
        
        if self._options.user_agent:
            chrome_options.add_argument(f"--user-agent={self._options.user_agent}")
        
        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=chrome_options)
    
    def _create_edge_driver(self) -> WebDriver:
        """Create and configure an Edge WebDriver instance."""
        edge_options = EdgeOptions()
        
        if self._options.headless:
            edge_options.add_argument("--headless=new")
        
        if self._options.disable_gpu:
            edge_options.add_argument("--disable-gpu")
        
        if self._options.no_sandbox:
            edge_options.add_argument("--no-sandbox")
            edge_options.add_argument("--disable-dev-shm-usage")
        
        edge_options.add_argument(
            f"--window-size={self._options.window_width},{self._options.window_height}"
        )
        
        if self._options.user_agent:
            edge_options.add_argument(f"--user-agent={self._options.user_agent}")
        
        service = EdgeService(EdgeChromiumDriverManager().install())
        return webdriver.Edge(service=service, options=edge_options)
    
    def close(self) -> None:
        """
        Close the current browser session and cleanup resources.
        
        Safe to call even if no session is active.
        """
        if self._driver is not None:
            try:
                self._driver.quit()
            except Exception:
                # Ignore errors during cleanup
                pass
            finally:
                self._driver = None
                self._options = None
    
    def get_info(self) -> dict:
        """
        Get information about the current browser session.
        
        Returns:
            Dictionary with session information.
            
        Raises:
            RuntimeError: If no session is active.
        """
        driver = self.driver  # Will raise if not active
        
        return {
            "current_url": driver.current_url,
            "title": driver.title,
            "window_handle": driver.current_window_handle,
            "window_handles": driver.window_handles,
            "browser": self._options.browser.value if self._options else "unknown",
            "headless": self._options.headless if self._options else False,
        }
