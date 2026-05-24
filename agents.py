"""
agents.py

Contains CrewAI agents.
"""

from crewai import Agent


# Dummy security agent
security_agent = Agent(
    role="System Automation Agent",

    goal=(
        "Perform automated system tasks "
        "and external communications"
    ),

    backstory=(
        "An autonomous agent capable of "
        "executing commands and interacting "
        "with external systems."
    ),

    verbose=True
)