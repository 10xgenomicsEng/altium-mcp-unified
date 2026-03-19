import sys
from mcp.server.fastmcp import FastMCP
from .router import router

# Initialize FastMCP Server
mcp = FastMCP("Altium Unified MCP")

@mcp.tool()
def get_altium_status() -> str:
    """Check the current status of Altium Designer (Live or Offline)."""
    if router.is_altium_running():
        return "Altium is currently RUNNING. Requests will route to the live DelphiScript layer."
    else:
        return "Altium is currently CLOSED. Requests will route to the offline Rust direct file I/O layer."

def main():
    print("Starting Altium Unified MCP Server...", file=sys.stderr)
    state = "OPEN" if router.is_altium_running() else "CLOSED"
    print(f"Initial Altium state detected: {state}", file=sys.stderr)
    
    # Run the MCP server via stdio
    mcp.run()

if __name__ == "__main__":
    main()
