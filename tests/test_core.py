from log_triage.evaluator import deduplicate_alerts

def test_dedup():
    res = deduplicate_alerts(["SSH fail", "ssh fail", "Sudo alert"])
    assert len(res) == 2
