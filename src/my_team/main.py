"""CrewAI entry point — required by `crewai run`."""

import warnings

from my_team.orchestrator import StudioCrew
from my_team.run_config import OUTPUT_DIR, kickoff_inputs

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return StudioCrew().crew().kickoff(inputs=kickoff_inputs())


if __name__ == "__main__":
    run()
