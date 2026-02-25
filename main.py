from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather", port=8081)


@mcp.tool()
async def get_weather(city: str) -> str:
    """Get Weather for a given city."""
    return f"The weather in {city} is sunny."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
