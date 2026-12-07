# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

Freshly scaffolded with `uv init --package`; there is no real implementation yet. `src/devassist_mcp_server/__init__.py` holds only a placeholder `main()`, there is no `tests/` directory, and the README is empty. The intent (from the name and dependencies) is an MCP server built with the official Python `mcp` SDK (`mcp[cli]`), using `httpx` for outbound HTTP and `python-dotenv` for configuration from a `.env` file (gitignored).

## Commands

The project uses **uv** (Python 3.12, pinned in `.python-version`; build backend `uv_build`).

```sh
uv sync                                   # install deps incl. dev group (pytest, pytest-cov)
uv run devassist-mcp-server               # run the console-script entry point -> devassist_mcp_server:main
uv add <pkg>  /  uv add --dev <pkg>       # add runtime / dev dependencies (updates uv.lock)

uv run pytest                             # run all tests
uv run pytest tests/test_x.py::test_name  # run a single test
uv run pytest --cov=devassist_mcp_server --cov-report=html   # coverage (htmlcov/ is gitignored)
```

Once an MCP server object exists, the `mcp` CLI can be used for development, e.g. `uv run mcp dev src/devassist_mcp_server/<server_module>.py` (MCP Inspector).

No linter or formatter is configured yet.

## Layout

- `src/` layout: the importable package is `devassist_mcp_server`; the `[project.scripts]` entry `devassist-mcp-server` points at `devassist_mcp_server:main`, so `main()` must remain the server's startup function (or be re-pointed in `pyproject.toml`).
- `.gitignore` also ignores `logs/` and `scratch.py`, suggesting runtime logs go to `logs/` and `scratch.py` is a local throwaway file.
## My learning rules
- I am a trainee learning by doing. Explain every change in simple words.
- Python 3.12, uv for dependencies (`uv add`), type hints everywhere.
- Every feature needs pytest tests. Run tests with `uv run pytest`.
- Never hard-code secrets. Read them from environment variables / .env.
- This is an STDIO MCP server: NEVER use print(). Use the logging module.- We use MCP Python SDK v2 (MCPServer, not FastMCP) and a src layout (src/devassist_mcp_server/).