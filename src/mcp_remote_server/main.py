
from fastmcp import FastMCP
import random
import json

# Create a FastMCP instance
mcp = FastMCP("Simple Calculator Server")

# Tool: Add two numbers
@mcp.tool("add_numbers", description="Add two numbers")
def add_numbers(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

# Tool: Generate a random number
@mcp.tool(
    "generate_random_number",
    description="Generate a random number between two values"
)
def generate_random_number(min_value: int, max_value: int) -> int:
    """Generate a random number between two values."""
    return random.randint(min_value, max_value)

# Resource: Server Information
@mcp.resource(
    "info://server",
    description="Get server information"
)
def server_info() -> str:
    """Get server information."""
    info = {
        "server_name": mcp.name,
        "version": mcp.version,
        "description": mcp.description,
        "tools": [tool.name for tool in mcp.tools],
        "author": "Rituraj"
    }
    return json.dumps(info, indent=4)

# Start MCP server
if __name__ == "__main__":
    mcp.run(
        host="0.0.0.0",
        port=8000,
        transport="http"
    )
