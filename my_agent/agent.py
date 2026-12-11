import os
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

# Define the single folder the agent is allowed to access
ALLOWED_DIR = os.path.abspath(r"D:\Google_ADK\accessible_files")

# Connect the MCP filesystem server restricted to ALLOWED_DIR
fs_tools = MCPToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="npx.cmd",
            args=["-y", "@modelcontextprotocol/server-filesystem", ALLOWED_DIR],
        ),
        timeout=30,
    )
)

# Attach fs_tools to root_agent
root_agent = Agent(
    model="gemini-3.5-flash",
    name="root_agent",
    description="A helpful assistant that manages files inside a restricted folder.",
    instruction=f"You can read, list, and manage files strictly inside {ALLOWED_DIR}. Never try to access paths outside this directory.",
    tools=[fs_tools],
)
