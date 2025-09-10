import asyncio
from mcp import ClientSession
from mcp.client.sse import sse_client

async def main():
    async with sse_client(url="http://localhost:8050/sse") as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # List of tools are available
            tools_result = await session.list_tools()
            print("Available tools: ")
            for tool in tools_result.tools:
                print(f" -- {tool.name}: {tool.description}")

            # Call the calculator tool
            result = await session.call_tool("add", arguments={"a": 10, "b": 20})
            print(f"10 + 20 = {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(main())