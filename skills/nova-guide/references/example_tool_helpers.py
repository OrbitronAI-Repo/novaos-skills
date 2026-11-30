"""Manual-derived helpers for an already authorized NovaOS execution context.

These functions do not provision services or run on import. Never pass secrets
in user text. Their live services require separate caller/resource checks.
"""
from novaos_client_sdk.mcp import MCPClient


def checked_data(result):
    """A transport response is not sufficient evidence of tool success."""
    data = result.data
    if not result.success or (isinstance(data, dict) and data.get("isError")):
        raise RuntimeError("The configured tool did not complete successfully.")
    return data


async def discover_tools(ctx):
    """Return descriptors; inspect exact name and input_schema before any call."""
    async with MCPClient(headers=ctx.to_execution_context().to_auth_headers()) as client:
        return await client.tools_list()


async def read_file(ctx, file_id):
    """Read one known, caller-accessible file; does not upload or index it."""
    if not isinstance(file_id, str) or not file_id.strip():
        raise ValueError("Supply the identifier returned for the authorized file.")
    return checked_data(await ctx.tools.files.download(file_id))


async def calculate_total(ctx):
    """Run a fixed calculation through the configured code service."""
    return checked_data(await ctx.tools.code.execute(
        "print(sum([2, 3, 5]))", language="python", timeout_ms=10000
    ))
