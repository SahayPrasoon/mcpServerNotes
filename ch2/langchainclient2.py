from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os
import sys
#before this we were running the mcp server in stdio transport and now we are running it in http transport so we need to change the client code accordingly
#so mcp server script path is changed to http transport server script path
#here we have given connection to our local stdio mcp server
mcp_server_script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ch1/mcp1Stdio_server.py")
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
        },
         "data_fetch_mcp_http":{
            "transport":"streamable-http",
            "url":"http://localhost:8050/mcp"
        }
    }
    )

    #list tools
    tools = await client.get_tools()   
    print("Available Tools:",tools)


if __name__ == "__main__":
    asyncio.run(main())