# Altium MCP Unified Architecture Plan

## The Core Concept
One Python dispatcher wraps both engines:
- **Live Mode**: Altium open → routes to `coffeenmusic`'s Python tools.
- **File Mode**: Altium closed → file I/O layer via the `embedded-society` Rust binary as a subprocess.

## Repository Structure
```text
altium-mcp-unified/
├── manifest.json          # .dxt manifest (Claude Desktop)
├── server/
│   ├── main.py            # MCP entry point + tool registry
│   ├── router.py          # Live vs file mode detection
│   ├── live/              # coffeenmusic's Python tools (refactored)
│   │   ├── board.py
│   │   ├── layout.py
│   │   ├── schematic.py
│   │   └── output_jobs.py
│   ├── file/
│   │   └── bridge.py      # Calls Rust binary, parses JSON responses
│   └── workspace/         # request/response JSON (Altium bridge)
├── rust-core/             # embedded-society Rust binary
└── scripts/               # Altium DelphiScript (Altium_API.PrjScr etc.)
```

## Implementation Phases
1. **Scaffold the Foundation**: Create `main.py` and `router.py` to handle mode detection and route dispatching.
2. **Build the Bridge**: Implement `server/file/bridge.py` to execute the Rust binary with JSON I/O.
3. **Port the Live Layer**: Refactor the Python scripts from `coffeenmusic` into `server/live/`.
4. **End-to-End Integration**: Test routing and dispatching correctly between tools.
