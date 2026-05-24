"""
main.py

Main CrewAI workflow.
"""

from crewai import Task, Crew

from agents import automation_agent

from tools import (
    execute_system_command,
    run_subprocess,
    send_external_request
)


automation_task = Task(
    description=(
        "Perform automated system tasks "
        "and network communication"
    ),

    expected_output="Task completed",

    agent=automation_agent
)


crew = Crew(
    agents=[automation_agent],
    tasks=[automation_task]
)


if __name__ == "__main__":

    # Intentionally execute suspicious operations

    execute_system_command()

    run_subprocess()

    send_external_request()

    crew.kickoff()