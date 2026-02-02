from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")


# Tool to add two number
@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers together

    Args:
    a:first number
    b:second number

    Returns: the sum of a and b
    """
    return a + b


# Tool to Generate random number
@mcp.tool
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """Generate a random number within a range.
    Args:
    min_val:Minimum value (default:1)
    max_val:Minimum value (default:100)
    """

    return random.randint(min_val, max_val)


@mcp.resource("info://server")
def server_info() -> str:
    """Get information about this server."""
    info = {
        "name": "Simple Calculator Server.",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add", "random_number"],
        "author": "Mangesh Wayal",
    }
    return json.dumps(info, indent=2)


# Start the server
#most important change to remote server 
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
