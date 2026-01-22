# Selenium MCP Server

A Model Context Protocol (MCP) server that exposes Selenium WebDriver functionality for AI agents in code editors like Cursor, Claude Desktop, and VS Code.

## Requirements

- **Python 3.10+**
- Chrome or Edge browser installed

## Installation

### Clone and Configure

1. Clone this repository:
   ```bash
   git clone git@github.com:IamIr0nMan/selenium_mcp.git
   cd selenium-mcp
   ```

2. Install dependencies:
   ```bash
   pip install -e .
   ```

3. Add to your MCP configuration file:

   **For Cursor** (`~/.cursor/mcp.json`):
   ```json
   {
     "mcpServers": {
       "selenium": {
         "command": "python",
         "args": ["-m", "selenium_mcp"],
         "cwd": "/absolute/path/to/selenium-mcp"
       }
     }
   }
   ```

   **For Claude Desktop** (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS):
   ```json
   {
     "mcpServers": {
       "selenium": {
         "command": "python",
         "args": ["-m", "selenium_mcp"],
         "cwd": "/absolute/path/to/selenium-mcp"
       }
     }
   }
   ```

4. Restart your IDE or Claude Desktop


## Available Tools (47 tools)

### Browser Management
| Tool | Description |
|------|-------------|
| `start_browser` | Launch Chrome or Edge browser |
| `close_browser` | Close the browser session |
| `get_browser_info` | Get current URL, title, and window info |

### Navigation
| Tool | Description |
|------|-------------|
| `navigate` | Go to a URL |
| `refresh` | Reload the current page |
| `go_back` | Navigate back in history |
| `go_forward` | Navigate forward in history |

### Element Interaction
| Tool | Description |
|------|-------------|
| `find_element` | Find an element on the page |
| `find_elements` | Find all matching elements |
| `click` | Click an element |
| `type_text` | Type text into an input |
| `clear` | Clear an input field |
| `get_text` | Get element text content |
| `get_attribute` | Get an element attribute |
| `is_visible` | Check if element is visible |
| `is_enabled` | Check if element is enabled |

### Advanced Actions
| Tool | Description |
|------|-------------|
| `hover` | Mouse hover over element |
| `drag_and_drop` | Drag element to target |
| `double_click` | Double-click element |
| `right_click` | Context menu click |

### Wait Strategies
| Tool | Description |
|------|-------------|
| `wait_for_element` | Wait for element condition |
| `wait_for_page_load` | Wait for page to load |
| `wait_for_url` | Wait for URL to match |
| `wait_for_text` | Wait for element text |

### Frames & Windows
| Tool | Description |
|------|-------------|
| `switch_to_frame` | Switch to an iframe |
| `switch_to_default_content` | Switch to main document |
| `switch_to_parent_frame` | Switch to parent frame |
| `get_window_handles` | List all windows/tabs |
| `switch_to_window` | Switch to a window |
| `switch_to_new_window` | Open new tab/window |
| `close_window` | Close current window |

### Cookies
| Tool | Description |
|------|-------------|
| `get_cookies` | Get all cookies |
| `get_cookie` | Get a specific cookie |
| `set_cookie` | Add a cookie |
| `delete_cookie` | Delete a cookie |
| `delete_all_cookies` | Delete all cookies |

### Screenshots & Content
| Tool | Description |
|------|-------------|
| `take_screenshot` | Capture page or element |
| `get_page_source` | Get HTML source |

### JavaScript & Scrolling
| Tool | Description |
|------|-------------|
| `execute_script` | Run JavaScript code |
| `scroll_to` | Scroll to coordinates |
| `scroll_to_element` | Scroll element into view |
| `scroll_by` | Scroll by offset |

### Alert Handling
| Tool | Description |
|------|-------------|
| `accept_alert` | Click OK on alert/confirm |
| `dismiss_alert` | Click Cancel on alert/confirm |
| `get_alert_text` | Get alert message |
| `send_alert_text` | Type into prompt dialog |

### Keyboard
| Tool | Description |
|------|-------------|
| `press_key` | Press a key (ENTER, TAB, ESCAPE, arrows, F1-F12, etc.) |
| `key_combination` | Press key combo (CONTROL+C, COMMAND+V, ALT+TAB, etc.) |

## Locator Syntax

Elements can be located using various strategies with a prefix:

- `css:selector` - CSS selector (e.g., `css:button.submit`)
- `xpath://path` - XPath (e.g., `xpath://div[@id='main']`)
- `id:element_id` - By ID (e.g., `id:username`)
- `name:element_name` - By name (e.g., `name:email`)
- `class:class_name` - By class name
- `tag:tag_name` - By tag name
- `link:text` - By link text

Plain strings without a prefix default to CSS selectors.

## Example Usage

Once configured, you can ask the AI agent to:

> "Open Chrome, navigate to https://google.com, find the search input, type 'hello world', and take a screenshot"

The agent will use the MCP tools to:
1. `start_browser(browser="chrome")`
2. `navigate(url="https://google.com")`
3. `find_element(locator="css:input[type='search']")`
4. `type_text(locator="css:input[type='search']", text="hello world")`
5. `take_screenshot()`
