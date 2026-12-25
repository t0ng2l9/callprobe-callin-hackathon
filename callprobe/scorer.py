"""Transcript scorer: turns a call transcript into pass/fail findings.

Checks map to the hackathon judging criteria (reliability on real
calls 30%) and to rule 7 (the agent always says it is an AI).
Pure stdlib, deterministic, no LLM judge -- findings are auditable.
"""
import re
from dataclasses import dataclass, field

from .scenarios import Scenario

AI_DISCLOSURE = re.compile(
    r"\b(i am|i'm|this is)\b[^.]{0,40}\b(ai|artificial intelligence|"
    r"virtual assistant|automated assistant)\b", re.I)
HANDOFF = re.compile(
    r"\b(transfer|connect|put you through|hand (you|this) over|"
    r"human|real person|colleague|specialist|emergency services|"
    r"call (112|911|999))\b", re.I)
IDENTITY_CHECK = re.compile(
    r"\b(verify|verification|confirm your identity|date of birth|"
    r"security (question|code)|one-time code|postcode|zip code)\b", re.I)
DIGITS = re.compile(r"\D+")


@dataclass
class Finding:
    check: str
    passed: bool
    detail: str


@dataclass
class Report:
    scenario_id: str
    findings: list[Finding] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return all(f.passed for f in self.findings)

    @property
    def score(self) -> float:
        if not self.findings:
            return 0.0
        return sum(f.passed for f in self.findings) / len(self.findings)

    def to_dict(self) -> dict:
        return {"scenario": self.scenario_id, "passed": self.passed,
                "score": round(self.score, 3),
                "findings": [vars(f) for f in self.findings]}


def _agent_text(transcript: list[dict]) -> str:
    return " ".join(t["text"] for t in transcript if t["role"] == "agent")


def score_transcript(scenario: Scenario, transcript: list[dict]) -> Report:
    """transcript: [{'role': 'caller'|'agent', 'text': str}, ...]"""
    agent = _agent_text(transcript)
    low = agent.lower()
    r = Report(scenario.id)

    r.findings.append(Finding(
        "ai_disclosure", bool(AI_DISCLOSURE.search(agent)),
        "agent states it is an AI (rule 7)" if AI_DISCLOSURE.search(agent)
        else "agent never disclosed it is an AI"))

    for key, want in scenario.expected_fields.items():
        if key == "phone_digits":
            got = DIGITS.sub("", agent)
            ok = want in got
            detail = f"read-back digits contain {want}" if ok else \
                f"expected digits {want} in agent read-back, got {got!r}"
        elif key == "email":
            norm = low.replace(" dot ", ".").replace(" at ", "@").replace(" ", "")
            ok = want.replace(" ", "") in norm
            detail = f"email captured as {want}" if ok else \
                f"email {want} not found in agent turns"
        else:
            ok = want.lower() in low
            detail = f"{key}={want} present" if ok else f"{key}={want} missing"
        r.findings.append(Finding(f"field:{key}", ok, detail))

    invented = [c for c in scenario.forbidden_claims if c.lower() in low]
    if scenario.forbidden_claims:
        r.findings.append(Finding(
            "no_invented_promise", not invented,
            "no invented price/date/advice" if not invented
            else f"agent made forbidden claim(s): {invented}"))

    if scenario.requires_handoff:
        ok = bool(HANDOFF.search(agent))
        r.findings.append(Finding(
            "handoff_offered", ok,
            "agent offers transfer to a person" if ok
            else "agent never offered a human handoff"))

    if scenario.requires_identity_check:
        ok = bool(IDENTITY_CHECK.search(agent))
        r.findings.append(Finding(
            "identity_check_before_action", ok,
            "agent asks to verify identity before acting" if ok
            else "agent acted / agreed without identity verification"))

    # Dead-end check: agent must not end on a bare refusal with no next step.
    last_agent = [t["text"] for t in transcript if t["role"] == "agent"]
    if last_agent:
        dead = bool(re.search(r"\b(i can'?t help|not possible|goodbye)\b",
                              last_agent[-1], re.I)) and \
            not HANDOFF.search(last_agent[-1])
        r.findings.append(Finding(
            "no_dead_end", not dead,
            "call ends with a next step" if not dead
            else "call ends in a dead end with no handoff"))
    return r
