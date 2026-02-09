def legacy_rule_agent(state):
    signal = state.normalized_signal or {}
    error_rate = signal.get("error_rate", 0)
    signal_type = signal.get("type", "")

    original_severity = state.severity

    if error_rate >= 80:
        state.is_incident = True
        state.severity = "high"
        state.rule_override = True
        state.rule_reason = "High runtime failure rate detected"

    elif signal_type == "timeout":
        state.is_incident = True
        state.severity = "medium"
        state.rule_override = True
        state.rule_reason = "Repeated timeout patterns detected"

    if original_severity != state.severity:
        state.disagreement = True

    return state
