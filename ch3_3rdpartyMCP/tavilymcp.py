from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file


#create instance of multiserver client
async def main(): #here creating a json file 
    client = MultiServerMCPClient(

    #langchain converts tools from server to langchain tools and makes them available in the client side
    #mcp server config json
    {
         "tavily_mcp_http":{
            "transport":"streamable-http",
            "url": "https://mcp.tavily.com/mcp/?tavilyApiKey=" + os.getenv("TAVILY_API_KEY")
        }
    }
    )

    #list tools
    tools = await client.get_tools()   
    for tool in tools:
        print("available tool", tool.name)

        #call the tool
        tavily_search = [tool for tool in tools if tool.name == "tavily_search"][0]
        result = await tavily_search.ainvoke({"query": "Hello from MCP client!"})
        print(result)


if __name__ == "__main__":
    asyncio.run(main())