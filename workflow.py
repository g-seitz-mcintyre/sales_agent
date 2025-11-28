import os
from datetime import date

import inquirer
from dotenv import load_dotenv
from mcp import StdioServerParameters, stdio_client
from strands import Agent
from strands.tools.mcp import MCPClient
from strands_tools import file_read, file_write, http_request

from classes import (
    OutreachSequenceOutput,
    PersonalizationIntelligenceOutput,
    ResearchAgentOutput,
)
from prompts import (
    outreach_orchestrator_prompt,
    personalization_agent_prompt,
    research_agent_prompt,
)
from subagents import (
    german_translator_agent,
    qa_agent,
    social_proof_agent,
    writer_agent,
)
from tools import recency_calculator

today_string = date.today().strftime("%a %d %b %Y")
today = date.today()

load_dotenv()

model = "us.anthropic.claude-sonnet-4-20250514-v1:0"

# Create MCP client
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

    # Create specialized agents
    research_agent = Agent(
        model=model,
        system_prompt=research_agent_prompt,
        tools=[
            firecrawl_tools,
            http_request,
            builtwith_tools,
            hubspot_tools,
            file_read,
            file_write,
            recency_calculator,
        ],
        # callback_handler=None,
    )
    personalization_agent = Agent(
        model=model,
        system_prompt=personalization_agent_prompt,
        tools=[file_read, file_write],
        # callback_handler=None,
    )
    outreach_agent = Agent(
        model=model,
        system_prompt=outreach_orchestrator_prompt,
        tools=[social_proof_agent, writer_agent, qa_agent, german_translator_agent],
        # callback_handler=None,
    )

    # Sequential workflow processing
    def process_workflow(
        company, contact, contact_title, product_context, outreach_language
    ):
        # Step 1: Research
        research_results = research_agent(
            f"Today's date is: **{today_string}**\n\n"
            f" - account_name: {company}\n\n"
            f" - contact_full_name: {contact}\n\n"
            f" - contact_title: {contact_title}\n\n"
            f" - product_context: {product_context}",
            structured_output_model=ResearchAgentOutput,
        )

        print(research_results.structured_output)

        # Step 2: Analysis
        personalization_results = personalization_agent(
            f"Today's date is: **{today_string}**\n\n"
            f"Research Agent's output: {research_results.structured_output}",
            structured_output_model=PersonalizationIntelligenceOutput,
        )

        print(personalization_results.structured_output)

        # Step 3: Report writing
        messages = outreach_agent(
            f"Today's date is: **{today_string}**\n\n"
            f"Create outreach messages to {research_results.structured_output.contact_overview.full_name} in {outreach_language} based on the following data:\n\n"
            f"<research_payload>\n{research_results.structured_output}\n</research_payload>\n\n"
            f"<personalization_payload>\n{personalization_results.structured_output}\n</personalization_payload>\n\n"
            f"<product_context>\n{product_context}\n</product_context>\n\n",
            structured_output_model=OutreachSequenceOutput,
        )

        return messages

    company = input("Enter the company name: ") or "Kärcher"
    contact = input("Enter the contact name: ") or "Manuel Stoll"
    contact_title = (
        input("Enter the contact title: ") or "Digital Transformation Manager"
    )

    question1 = [
        inquirer.List(
            "product_context",
            message="What is the value proposition?",
            choices=[
                "Cheil Germany helps B2C ecommerce brands optimize their performance accross online marketplaces (Amazon, eBay, Otto, MediaMarkt/Saturn etc.) with high quality content and advanced digital shelf analytics.",
                "Cheil Germany helps B2C ecommerce brands create unified & personalized customer experiences using Adobe Experience Platform solutions.",
            ],
        ),
    ]

    product_context = inquirer.prompt(question1)["product_context"]

    question2 = [
        inquirer.List(
            "outreach_language",
            message="What is the outreach language?",
            choices=["English", "Deutsch"],
        ),
    ]

    outreach_language = inquirer.prompt(question2)["outreach_language"]

    messages = process_workflow(
        company, contact, contact_title, product_context, outreach_language
    )

    emails = []
    for email in messages.structured_output.emails:
        emails.append("\n".join([email.subject_line, email.body]) + "\n\n" + "-" * 100)

    with open(f"output/outreach_{company}_{contact}.txt", "w") as f:
        f.write("\n\n".join(emails))
