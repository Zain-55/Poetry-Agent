from connection import config
from agents import Agent, Runner, trace
from multi_agents import dramatic_agent, narrative_agent, lyric_agent
from openai.types.responses import ResponseTextDeltaEvent
import asyncio
import chainlit as cl
from dotenv import load_dotenv

load_dotenv()

Orchestrator = Agent(
    name="Orchestrator",
    instructions="""
    You are an orchestrator agent. handoffs the task to specific agent and You are responsible for coordinating the work of the dramatic,narrative and lyric agents.""",
    handoffs=[dramatic_agent, narrative_agent, lyric_agent] 
)


@cl.on_chat_start
async def start():
    """Initialize the chat session"""
    welcome_message = (
        "Welcome to Poetry Analysis Assistant! 🎭📝\n"
        "Just share a poem and I'll provide a comprehensive analysis!"
    )
    await cl.Message(content=welcome_message).send()


@cl.on_message
async def main(message: cl.Message):
    """Handle incoming messages and analyze poems"""
    try:
        with trace("Poetry_Agent"):
            # Create a response message for streaming
            response_message = cl.Message(content="")
            await response_message.send()

        # Run the orchestrator agent with streaming
            result = Runner.run_streamed(
                Orchestrator, input=message.content, run_config=config)

        # Stream the response tokens
            async for event in result.stream_events():
                if event.type == 'raw_response_event' and isinstance(event.data, ResponseTextDeltaEvent):
                    delta = event.data.delta or ""
                    await response_message.stream_token(delta)

        # Send the final message
                await response_message.send()

    except Exception as e:
        error_msg = f"Sorry, I encountered an error: {str(e)}"
        await cl.Message(content=error_msg).send()

if __name__ == "__main__":
    asyncio.run(main())
