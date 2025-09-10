import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server_parameters = StdioServerParameters(
        command="python3",
        args=["server.py"]
    )

    # connect to server
    async with stdio_client(server_parameters) as (read_stream, write_stream):
        async with ClientSession(read_stream=read_stream, write_stream=write_stream) as session:
            await session.initialize()

            # List the available tools
            tools_result  = await session.list_tools()
            print("Available tools")
            for tool in tools_result.tools:
                print(f" -- {tool.name} : {tool.description}")

            # call our calculator tool
            result = await session.call_tool("add", arguments={"a": 3, "b": 10})
            print(f"3 + 10 : {result.content[0].text}")

if __name__ == "__main__":
    asyncio.run(main())