import sys
import json
import subprocess
import logging
from pathlib import Path
from typing import Dict, Any

logger = logging.getLogger("AltiumMCPFileBridge")

# Path to the compiled Rust binary
RUST_BIN_PATH = Path(__file__).parent.parent.parent / "rust-core" / "target" / "release" / "altium-designer-mcp.exe"

class RustBridgeError(Exception):
    pass

async def call_rust_engine(tool_name: str, arguments: dict) -> dict:
    """
    Shell out to the Rust altium-designer-mcp binary with standard MCP JSON-RPC arguments 
    via standard I/O (stdio).
    """
    if not RUST_BIN_PATH.exists():
        raise RustBridgeError(f"Rust binary not found at {RUST_BIN_PATH}. Ensure the rust-core project is built.")
        
    payload = {
        "jsonrpc": "2.0",
        "method": "call_tool",
        "params": {
            "name": tool_name,
            "arguments": arguments
        },
        "id": 1
    }
    
    try:
        # Pass JSON via stdin and read JSON from stdout
        process = subprocess.Popen(
            [str(RUST_BIN_PATH)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        req_str = json.dumps(payload) + "\n"
        stdout, stderr = process.communicate(input=req_str, timeout=15)
        
        if process.returncode != 0:
            logger.error(f"Rust binary stderr: {stderr}")
            raise RustBridgeError(f"Rust engine failed with exit code {process.returncode}")
            
        # Parse the JSON-RPC response
        for line in stdout.splitlines():
            try:
                resp = json.loads(line)
                if "id" in resp and resp["id"] == 1:
                    return resp
            except json.JSONDecodeError:
                continue
                
        raise RustBridgeError("Valid JSON-RPC response not found in stdout.")
        
    except subprocess.TimeoutExpired:
        process.kill()
        raise RustBridgeError("Rust engine timed out.")
