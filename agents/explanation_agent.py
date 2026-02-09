def explanation_agent(state):
    if not state.decision:
        state.decision = "No immediate action required"

    explanation = (
        f"Incident detected with severity {state.severity}. "
        f"Recommended action: {state.decision}."
    )

    if state.impacted_services:
        explanation += f" Impacted services: {state.impacted_services}."

    if state.rule_override:
        explanation += (
            f" Decision influenced by legacy rule: {state.rule_reason}."
        )

    state.explanation = explanation
    return state
