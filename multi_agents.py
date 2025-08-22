from agents import Agent
# from functions import analyze_dramatic_poem, analyze_lyric_poem, analyze_narrative_poem
lyric_agent = Agent(
    name="Lyric Analyst Agent",
    instructions="""
        You analyze lyric poetry focusing on emotions, feelings, and musicality.
        Provide insights about the poem's mood, use of rhythm, and personal voice.
        Your analysis should be in English.
    """,
    # tools=[analyze_lyric_poem]
)

narrative_agent = Agent(
    name="Narrative Analyst Agent",
    instructions="""
    You are a narrative structure analysis agent. Identify any story structure, character development, or sequence of events within the poetry. If no narrative elements are found, state so and provide a brief reason.""",
    # tools=[analyze_narrative_poem]
)
dramatic_agent = Agent(
    name="Dramatic Analyst Agent",
    instructions="""
    You are a dramatic poetry analysis agent. Detect emotional intensity, dramatic language, or psychological conflict in the poetry and explain it. If no dramatic elements are found, state so and provide a brief reason.""",
    # tools=[analyze_dramatic_poem]
)
