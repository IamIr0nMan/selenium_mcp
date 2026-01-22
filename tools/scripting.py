"""
JavaScript execution tools for Selenium MCP.
"""

from mcp.server.fastmcp import FastMCP

from selenium_mcp.session_manager import SessionManager


def register_scripting_tools(mcp: FastMCP) -> None:
    """Register JavaScript execution tools with the MCP server."""
    
    @mcp.tool()
    def execute_script(script: str, *args) -> dict:
        """
        Execute JavaScript in the browser.
        
        Args:
            script: JavaScript code to execute. Use 'return' to get a value back.
                Example: "return document.title"
            
        Returns:
            Dictionary with script execution result.
        """
        session = SessionManager.get_instance()
        
        try:
            driver = session.driver
            result = driver.execute_script(script)
            
            return {
                "status": "success",
                "result": result,
            }
        except RuntimeError as e:
            return {"status": "error", "error": str(e)}
        except Exception as e:
            return {"status": "error", "error": f"Script execution failed: {str(e)}"}
