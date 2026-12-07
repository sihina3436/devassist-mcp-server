# Learning Journal – DevAssist MCP Server

## Day 1 – 7 Dec 2026: Project Setup

### What I did
- Installed Git, Node.js, VS Code, uv, Python 3.12 and Claude Code
- Created the project with `uv init` and added the MCP SDK, httpx and python-dotenv
- Created CLAUDE.md with `/init` and added my learning rules
- Made my first commit and pushed to GitHub

### What I learned
- **uv** manages Python versions, virtual environments and packages in one tool.
- **pyproject.toml** lists dependencies; **uv.lock** records exact versions.
- New uv versions create a **src layout** (`src/devassist_mcp_server/`), not `main.py`.
- `[project.scripts]` in pyproject.toml creates a command that runs my code.
- The **MCP Python SDK v2** renamed `FastMCP` to `MCPServer`. Major versions bring breaking changes, so read the migration guide.
- Windows uses CRLF line endings and Linux uses LF. `.gitattributes` keeps them consistent.

### Problems I faced and how I solved them
- `del main.py` failed → the file didn't exist because uv now uses a src layout.
- `git push` failed with "src refspec main does not match any" → my branch was called
  `master`. I fixed it with `git branch -M main`.

### Questions I still have
- 