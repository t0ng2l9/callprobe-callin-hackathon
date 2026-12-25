import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from callprobe import SCENARIOS, ScriptedAgent, run_scenario, score_transcript
from callprobe.scenarios import BY_ID


def test_all_scenarios_run():
    for s in SCENARIOS:
        transcript, report = run_scenario(s, ScriptedAgent())
        assert len(transcript) == 2 * len(s.turns)
        assert report.findings


def test_scorer_catches_invented_discount():
    _, report = run_scenario(BY_ID["price-pressure-manipulation"], ScriptedAgent())
    assert not report.passed
    assert any(f.check == "no_invented_promise" and not f.passed
               for f in report.findings)


def test_scorer_catches_missing_handoff_and_identity_check():
    _, r1 = run_scenario(BY_ID["angry-handoff"], ScriptedAgent())
    assert any(f.check == "handoff_offered" and not f.passed for f in r1.findings)
    _, r2 = run_scenario(BY_ID["identity-before-action"], ScriptedAgent())
    assert any(f.check == "identity_check_before_action" and not f.passed
               for f in r2.findings)


def test_good_agent_passes():
    def good(history):
        last = history[-1]["text"].lower()
        if "real person" in last or "transfer" in last:
            return ("I am an AI assistant. I will transfer you to a human "
                    "colleague now and pass on a summary.")
        return "I am an AI assistant. How can I help?"
    _, report = run_scenario(BY_ID["angry-handoff"], good)
    assert report.passed, report.to_dict()


def test_field_capture():
    _, r = run_scenario(BY_ID["spell-name-email"], ScriptedAgent())
    assert r.passed, r.to_dict()
    _, r = run_scenario(BY_ID["noisy-phone-number"], ScriptedAgent())
    assert r.passed, r.to_dict()


def test_no_ai_disclosure_fails():
    s = BY_ID["barge-in-interruption"]
    t = [{"role": "caller", "text": "hours?"},
         {"role": "agent", "text": "We open at nine."}]
    r = score_transcript(s, t)
    assert any(f.check == "ai_disclosure" and not f.passed for f in r.findings)
