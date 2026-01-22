"""
JavaScript alert handling tools for Selenium MCP.
"""

from typing import Optional
from mcp.server.fastmcp import FastMCP

from selenium.common.exceptions import NoAlertPresentException

from selenium_mcp.session_manager import SessionManager


def register_alert_tools(mcp: FastMCP) -> None:
    """Register JavaScript alert handling tools with the MCP server."""
    
    @mcp.tool()
    def accept_alert() -> dict:
        """
        Accept (click OK on) a JavaScript alert, confirm, or prompt dialog.
        
        Returns:
            Dictionary with acceptance status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            alert = driver.switch_to.alert
            alert_text = alert.text
            alert.accept()
            
            return {
                "status": "success",
                "message": "Alert accepted",
                "alert_text": alert_text,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoAlertPresentException:
            return {"status": "error", "error": "No alert present"}
        except Exception as e:
            return {"status": "error", "error": f"Accept alert failed: {str(e)}"}
    
    @mcp.tool()
    def dismiss_alert() -> dict:
        """
        Dismiss (click Cancel on) a JavaScript alert, confirm, or prompt dialog.
        
        Returns:
            Dictionary with dismissal status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            alert = driver.switch_to.alert
            alert_text = alert.text
            alert.dismiss()
            
            return {
                "status": "success",
                "message": "Alert dismissed",
                "alert_text": alert_text,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoAlertPresentException:
            return {"status": "error", "error": "No alert present"}
        except Exception as e:
            return {"status": "error", "error": f"Dismiss alert failed: {str(e)}"}
    
    @mcp.tool()
    def get_alert_text() -> dict:
        """
        Get the text from a JavaScript alert, confirm, or prompt dialog.
        
        Returns:
            Dictionary with alert text.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            alert = driver.switch_to.alert
            alert_text = alert.text
            
            return {
                "status": "success",
                "text": alert_text,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoAlertPresentException:
            return {"status": "error", "error": "No alert present"}
        except Exception as e:
            return {"status": "error", "error": f"Get alert text failed: {str(e)}"}
    
    @mcp.tool()
    def send_alert_text(text: str) -> dict:
        """
        Send text to a JavaScript prompt dialog.
        
        Args:
            text: Text to type into the prompt dialog.
            
        Returns:
            Dictionary with send status.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            alert = driver.switch_to.alert
            alert.send_keys(text)
            
            return {
                "status": "success",
                "message": f"Sent text to alert: {text}",
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except NoAlertPresentException:
            return {"status": "error", "error": "No alert present"}
        except Exception as e:
            return {"status": "error", "error": f"Send alert text failed: {str(e)}"}
