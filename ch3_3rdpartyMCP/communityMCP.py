from unittest import result

from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os
import sys

#create instance of multiserver client
async def main(): #here creating a json file 
    client = MultiServerMCPClient(

    #langchain converts tools from server to langchain tools and makes them available in the client side
    #mcp server config json
    #this is client code we do not need to make call in client
    {
        "data_fetch_mcp_stdio":{
            "transport":"stdio",
            "command":"uvx",
            "args":["duckduckgo-mcp-server"]
        }
    }
    )

    #list tools
    tools = await client.get_tools()   
    for tool in tools:
        print("Available Tool:",tool.name)

        #call the tool
        fetch_tool = tools[0]

        result = await fetch_tool.ainvoke({"query": "Hello from MCP client!"})
        print(result)


if __name__ == "__main__":
    asyncio.run(main())