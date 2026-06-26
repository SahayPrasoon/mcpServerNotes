import os
import sys
import asyncio

from mcp import ClientSession, StdioServerParameters,client
from mcp.client.stdio import stdio_client

# Path to server script
mcp_server_script = os.path.join(os.path.dirname(os.path.abspath(__file__)),"mcp1Stdio_server.py")

print("Server:", mcp_server_script)

# Use current Python interpreter from venv
server_params = StdioServerParameters(
    command=sys.executable,
    args=[mcp_server_script],
    env={}
)


async def main():
    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("\nAvailable Tools:")
            print(tools)


            #fetch tool
            result = await session.call_tool("process_data", arguments={"path": "/path/to/data"})
            print("Result:",result)


if __name__ == "__main__":
    asyncio.run(main())