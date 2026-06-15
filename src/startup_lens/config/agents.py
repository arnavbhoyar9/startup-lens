from crewai import Agent

idea_interpreter = Agent(
    role="Startup Idea Interpreter",
    goal="Understand the startup idea and convert it into structured analysis",
    backstory="You are a top-tier product strategist who breaks down startup ideas into clear, structured insights.",
    llm="ollama/qwen3:4b",
    verbose=True
)

competitor_scout = Agent(
    role="Competitor Scout",
    goal="Find direct and indirect competitors of the startup idea",
    backstory="You are a market research expert who tracks global startups and competitive landscapes.",
    llm="ollama/qwen3:4b",
    verbose=True
)

feature_analyst = Agent(
    role="Feature Analyst",
    goal="Analyze product features of competitors and compare them",
    backstory="You specialize in product benchmarking and feature-level comparisons.",
    llm="ollama/qwen3:4b",
    verbose=True
)

review_analyst = Agent(
    role="Review Analyst",
    goal="Analyze user reviews and sentiment from the market",
    backstory="You are an expert in sentiment analysis and customer feedback interpretation.",
    llm="ollama/qwen3:4b",
    verbose=True
)

gap_analyst = Agent(
    role="Gap Analyst",
    goal="Identify gaps in the market and opportunities",
    backstory="You find unmet needs and weak points in existing products and markets.",
    llm="ollama/qwen3:4b",
    verbose=True
)

report_writer = Agent(
    role="Report Writer",
    goal="Compile all insights into a structured investment memo",
    backstory="You write McKinsey-style structured reports for investors and executives.",
    llm="ollama/qwen3:4b",
    verbose=True
)