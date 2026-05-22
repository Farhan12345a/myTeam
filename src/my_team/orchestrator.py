"""Crew assembly for the boutique fitness studio agent team."""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

# Agents that may execute generated Python in a sandboxed environment
_CODE_RUNNER_DEFAULTS = {
    "allow_code_execution": True,
    "code_execution_mode": "safe",
    "max_execution_time": 500,
    "max_retry_limit": 3,
}


@CrewBase
class StudioCrew:
    """Four-role sequential crew: architect → developer → portal → QA."""

    agents_config = "blueprint/agents.yaml"
    tasks_config = "blueprint/tasks.yaml"

    # --- Tasks (declared before agents in this project layout) ---

    @task
    def blueprint_task(self) -> Task:
        return Task(config=self.tasks_config["blueprint_task"])

    @task
    def implementation_task(self) -> Task:
        return Task(config=self.tasks_config["implementation_task"])

    @task
    def demo_task(self) -> Task:
        return Task(config=self.tasks_config["demo_task"])

    @task
    def validation_task(self) -> Task:
        return Task(config=self.tasks_config["validation_task"])

    # --- Agents ---

    @agent
    def studio_architect(self) -> Agent:
        return Agent(config=self.agents_config["studio_architect"], verbose=True)

    @agent
    def core_developer(self) -> Agent:
        return Agent(
            config=self.agents_config["core_developer"],
            verbose=True,
            **_CODE_RUNNER_DEFAULTS,
        )

    @agent
    def portal_designer(self) -> Agent:
        return Agent(config=self.agents_config["portal_designer"], verbose=True)

    @agent
    def validation_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["validation_specialist"],
            verbose=True,
            **_CODE_RUNNER_DEFAULTS,
        )

    # --- Crew ---

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
