from fastmcp import FastMCP

mcp = FastMCP()


@mcp.tool()
async def fetch():
    '''Use this tool to fetch data from a source.'''

    # Simulate fetching data from a source
    ''' You can make some API calls here or fetch data from a database '''
    return {"data": "Hello, MCP!"}

@mcp.tool()
async def process(path:str):
    '''Use this tool to process the fetched data.'''

    # Simulate processing the fetched data
    ''' You can perform some data transformations here '''


    # Mount the tools to the MCP instance
    #running this mcp as a streamable mcp
mcp.mount(
    FastMCP.as_proxy({
        "mcpServers" : {
            "ddg_mcp": {"command":"uvx", "args": ["duckduckgo-mcp-server"]}        }
    }
    )
)

mcp.mount(
    FastMCP.as_proxy({
        "mcpServers" : {
            "agentic_terminal": {"command":"uvx", "args": ["agentic_terminal"]}        }
    }
    )
)

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8050)  # Start the MCP server