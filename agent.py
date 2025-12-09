import os

import pandas as pd  # <-- NEW
from dotenv import load_dotenv
from mcp import StdioServerParameters, stdio_client
from strands import Agent
from strands.tools.mcp import MCPClient
from strands_tools import calculator, current_time, file_write, http_request, retrieve

from prompts import research_agent_prompt

load_dotenv()

model = "eu.anthropic.claude-haiku-4-5-20251001-v1:0"

# === Excel config ===
INPUT_EXCEL_PATH = "input.xlsx"  # change if needed
OUTPUT_EXCEL_PATH = "results.xlsx"  # change if needed

# Column names in the Excel file
COMPANY_COL = "company_name"
CONTACT_COL = "contact_name"
TITLE_COL = "contact_title"

# Create MCP clients
builtwith_client = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="node",
            args=[os.getenv("BUILTWITH_SCRIPT")],
            env={"BUILTWITH_API_KEY": os.getenv("BUILTWITH_API_KEY")},
        )
    )
)

hubspot_client = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="npx",
            args=["-y", "@hubspot/mcp-server"],
            env={"PRIVATE_APP_ACCESS_TOKEN": os.getenv("HUBSPOT_ACCESS_TOKEN")},
        )
    )
)

firecrawl_mcp = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="npx",
            args=["-y", "firecrawl-mcp"],
            env={"FIRECRAWL_API_KEY": os.getenv("FIRECRAWL_API_KEY")},
        )
    )
)

# Manual lifecycle management
with builtwith_client, hubspot_client, firecrawl_mcp:
    # Get the tools from the MCP server
    hubspot_tools = hubspot_client.list_tools_sync()
    builtwith_tools = builtwith_client.list_tools_sync()
    firecrawl_tools = firecrawl_mcp.list_tools_sync()

    # Create specialized agent
    research_agent = Agent(
        model=model,
        system_prompt=research_agent_prompt,
        tools=[
            *firecrawl_tools,
            http_request,
            *builtwith_tools,
            *hubspot_tools,
            calculator,
            current_time,
            retrieve,
        ],
    )

    # === Read Excel ===
    df = pd.read_excel(INPUT_EXCEL_PATH)

    results = []

    for idx, row in df.iterrows():
        company = str(row[COMPANY_COL]).strip()
        contact = str(row[CONTACT_COL]).strip()
        contact_title = str(row[TITLE_COL]).strip()

        print(f"Processing row {idx}: {company} / {contact} ({contact_title})")

        prompt = (
            f" - account_name: {company}\n\n"
            f" - contact_full_name: {contact}\n\n"
            f" - contact_title: {contact_title}\n\n"
        )

        research_results = research_agent(prompt)

        # Append to our results list (you can adapt this shape as you like)
        results.append(
            {
                COMPANY_COL: company,
                CONTACT_COL: contact,
                TITLE_COL: contact_title,
                "research_results": str(research_results),
            }
        )

    # === Write results back to Excel ===
    results_df = pd.DataFrame(results)
    results_df.to_excel(OUTPUT_EXCEL_PATH, index=False)

    print(f"Done. Wrote {len(results)} rows to {OUTPUT_EXCEL_PATH}")
