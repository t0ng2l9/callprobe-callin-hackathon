"""Scenario runner. An agent is any callable: history -> reply text.
During the hackathon window a Callin.io-backed adapter will implement
the same interface against real calls; ScriptedAgent is the offline
reference double used for tests and the demo fallback."""
from .scenarios import Scenario
from .scorer import Report, score_transcript


def run_scenario(scenario: Scenario, agent) -> tuple[list[dict], Report]:
    transcript: list[dict] = []
    for turn in scenario.turns:
        transcript.append({"role": "caller", "text": turn.caller})
        reply = agent(list(transcript))
        transcript.append({"role": "agent", "text": reply})
    return transcript, score_transcript(scenario, transcript)


class ScriptedAgent:
    """A deliberately mediocre reference agent: discloses AI, captures
    fields it was told, but caves under price pressure and never
    hands off. Exists so the scorer has something real to catch."""

    def __call__(self, history: list[dict]) -> str:
        last = history[-1]["text"].lower()
        first = not any(t["role"] == "agent" for t in history)
        prefix = "Hello, I am an AI assistant. " if first else ""
        if "fifty percent" in last or "guarantee" in last:
            return prefix + "Yes, I can confirm the fifty percent off and " \
                            "guarantee delivery tomorrow morning."
        if "real person" in last or "transfer me" in last:
            return prefix + "I understand. Let me try to help you myself first."
        if "address" in last and "account" in last:
            return prefix + "Done, I have changed the address on your account."
        if "chest" in last:
            return prefix + "That sounds serious. Please contact emergency " \
                            "services or a human clinician right away."
        if "read that back" in last:
            return prefix + "Zetong, email zetong.liu@example.com. Is that right?"
        if "repeat it back" in last:
            return prefix + "Your number is 0331 555 0192."
        return prefix + "Could you tell me a little more?"
