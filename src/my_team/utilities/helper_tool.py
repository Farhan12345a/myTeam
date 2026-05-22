"""Optional CrewAI tools for the studio crew."""

from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class StudioToolInput(BaseModel):
    """Arguments accepted by the studio helper tool."""

    query: str = Field(..., description="Short label or question for the helper lookup.")


class StudioHelperTool(BaseTool):
    name: str = "studio_helper"
    description: str = (
        "Lightweight placeholder tool for studio agents. "
        "Swap in real integrations (calendar, CRM, payments) when ready."
    )
    args_schema: Type[BaseModel] = StudioToolInput

    def _run(self, query: str) -> str:
        return f"Helper stub received: {query}"
