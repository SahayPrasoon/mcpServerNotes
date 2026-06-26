from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os
import sys

mcp_server_script = os.path.join(os.path.dirname(os.path.abspath(__file__)),"mcp1Stdio_server.py")
venv_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".venv/bin/python")

#create instance of multiserver client
async def main(): #here creating a json file 
    client = MultiServerMCPClient(

    #langchain converts tools from server to langchain tools and makes them available in the client side
    #mcp server config json
    {
        "data_fetch_mcp_stdio":{
            "transport":"stdio",
            "command":sys.executable,
            "args":[mcp_server_script]
        }
    }
    )

    #list tools
    tools = await client.get_tools()   
    print("Available Tools:",tools)


if __name__ == "__main__":
    asyncio.run(main())