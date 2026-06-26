from fastmcp import FastMCP 

mcp = FastMCP() # this is an mcp server instance 

#start the server o

@mcp.tool()
async def fetch_data():
    '''Fetch data from the MCP server.''' #this is getting converted as description of the tool in the client side

    #simulate some data fetching logic
    return "Hello from MCP server!" 


@mcp.tool()

def process_data(path: str):
    '''Process the data fetched from the MCP server.'''

    #simulate some data processing logic
     # just an example of processing
    return {"processed_data": f"Data has been processed successfully {path}."}

if __name__ == "__main__":
    mcp.run(transport="stdio")  # start the MCP server

    
