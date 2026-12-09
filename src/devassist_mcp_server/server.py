"""DevAssist MCP server: gives AI agents tools to work with GitHub."""  

import logging
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from mcp.server.mcpserver import MCPServer 

PROJECT_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    handlers=[logging.FileHandler(LOG_DIR / "devassist.log", encoding="utf-8")],
)
logger = logging.getLogger("devassist")

mcp = MCPServer("devassist")

SRI_LANKA_TZ = ZoneInfo("Asia/Colombo")
TIME_FORMAT = "%Y-%m-%d %H:%M:%S %Z (UTC%z)"

@mcp.tool()
def get_current_time() -> str:
    """Get the current date and time in Sri Lanka (Asia/Colombo time zone)."""
    logger.info("get_current_time called")
    now = datetime.now(SRI_LANKA_TZ)
    return now.strftime(TIME_FORMAT)


@mcp.tool()
def get_time_in_zone(zone: str) -> str:
    """Get the current date and time in any time zone.

    Use an IANA time zone name, for example 'Asia/Tokyo' or 'Europe/London'.
    """
    logger.info("get_time_in_zone called with zone=%s", zone)
    if not zone or not zone.strip():
        return "No time zone given. Please provide an IANA name like 'Asia/Tokyo' or 'Europe/London'."
    try:
        tz = ZoneInfo(zone)
    except (ZoneInfoNotFoundError,ValueError):
        logger.warning("Unknown time zone: %s", zone)
        return f"Unknown time zone '{zone}'. Use an IANA name like 'Asia/Tokyo' or 'Europe/London'."
    
          
    now = datetime.now(tz)
    return now.strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)")


def main() -> None:
    """Start the MCP server using the STDIO transport."""
    logger.info("Starting DevAssist MCP server")
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()

