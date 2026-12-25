"""CallProbe: repeatable reliability tests for AI phone agents.

Pre-existing library (declared per Callin.io Hackathon rule 6).
The hackathon project built during 8-10 Jan 2027 will plug this
library into the Callin.io API/MCP; this package itself contains
no Callin.io integration and makes no phone calls.
"""
from .scenarios import SCENARIOS, Scenario, Turn
from .scorer import Finding, Report, score_transcript
from .runner import run_scenario, ScriptedAgent

__all__ = ["SCENARIOS", "Scenario", "Turn", "Finding", "Report",
           "score_transcript", "run_scenario", "ScriptedAgent"]
__version__ = "0.1.0"
