import os

from dotenv import load_dotenv
from mcp import StdioServerParameters, stdio_client
from strands import Agent, tool
from strands.tools.mcp import MCPClient
from strands_tools import http_request

load_dotenv()

from prompts import (
    GERMAN_TRANSLATOR_PROMPT,
    QA_AGENT_PROMPT,
    SOCIAL_PROOF_AGENT_PROMPT,
    WRITER_AGENT_PROMPT,
)

model = "us.anthropic.claude-haiku-4-5-20251001-v1:0"


@tool
def social_proof_agent(query: str) -> str:
    """
    Gather and summarize relevant, factual, and recent social proof, case studies, or client examples from the cheil.de website.

    Args:
        query: A query to gather social proof

    Returns:
        A summary of the social proof
    """

    firecrawl_mcp = MCPClient(
        lambda: stdio_client(
            StdioServerParameters(
                command="npx",
                args=["-y", "firecrawl-mcp"],
                env={"FIRECRAWL_API_KEY": os.getenv("FIRECRAWL_API_KEY")},
            )
        )
    )

    with firecrawl_mcp:
        firecrawl_tools = firecrawl_mcp.list_tools_sync()

        try:
            # Strands Agents SDK makes it easy to create a specialized agent
            agent = Agent(
                model=model,
                system_prompt=SOCIAL_PROOF_AGENT_PROMPT,
                tools=[firecrawl_tools],
            )

            # Call the agent and return its response
            response = agent(query)

            return str(response)
        except Exception as e:
            return f"Error in social proof agent: {str(e)}"


@tool
def writer_agent(query: str) -> str:
    """
    Specialist in writing persuasive, value-driven, skimmable email copy.

    Args:
        query: A query to write email copy

    Returns:
        A persuasive, value-driven, skimmable email copy
    """
    try:
        agent = Agent(
            model=model,
            system_prompt=WRITER_AGENT_PROMPT,
        )

        # Call the agent and return its response
        response = agent(query)
        return str(response)
    except Exception as e:
        return f"Error in writer agent: {str(e)}"


@tool
def german_translator_agent(query: str) -> str:
    """
    Specialist in translating email copy into German.

    Args:
        query: A query to translate email copy into German

    Returns:
        A translated email copy in German
    """
    try:
        agent = Agent(
            model=model,
            system_prompt=GERMAN_TRANSLATOR_PROMPT,
        )

        # Call the agent and return its response
        response = agent(query)
        return str(response)
    except Exception as e:
        return f"Error in german translator agent: {str(e)}"


@tool
def qa_agent(query: str) -> str:
    """
    Specialist in reviewing and refining email copy.

    Args:
        query: A query to review, fact check, and refine email copy

    Returns:
        A reviewed and refined email copy
    """

    firecrawl_mcp = MCPClient(
        lambda: stdio_client(
            StdioServerParameters(
                command="npx",
                args=["-y", "firecrawl-mcp"],
                env={"FIRECRAWL_API_KEY": os.getenv("FIRECRAWL_API_KEY")},
            )
        )
    )

    with firecrawl_mcp:
        firecrawl_tools = firecrawl_mcp.list_tools_sync()

        try:
            agent = Agent(
                model=model,
                system_prompt=QA_AGENT_PROMPT,
                tools=[firecrawl_tools],
            )

            # Call the agent and return its response
            response = agent(query)
            return str(response)
        except Exception as e:
            return f"Error in qa agent: {str(e)}"
