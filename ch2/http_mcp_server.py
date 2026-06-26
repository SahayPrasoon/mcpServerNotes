from fastmcp import FastMCP 

mcp = FastMCP() # this is an mcp server instance 

#start the server o

@mcp.tool()
async def fetch_data_http():
    '''Fetch data from the MCP server.''' #this is getting converted as description of the tool in the client side

    #simulate some data fetching logic
    return "Hello from MCP server!" 


@mcp.tool()

async def process_data_http(path: str):
    '''Process the data fetched from the MCP server.'''

    #simulate some data processing logic
     # just an example of processing
    return {"processed_data": f"Data has been processed successfully {path}."}

if __name__ == "__main__":
    #using htttp transport to run the server
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8050)  # start the MCP server

    
