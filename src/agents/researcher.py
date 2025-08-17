from crewai import Agent

researcher_agent = Agent(
    role="Researcher",
    goal="Find and summarise relevant information on a given topic succinctly.",
    backstory="A detail-oriented analyst who gathers reliable information and presents it in a clear, concise manner.",
)
