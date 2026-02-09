def decision_agent(state):
    if not state.is_incident:
        state.decision = "Monitor only"
        return state

    if state.severity == "high":
        state.decision = "Rollback last deploy and alert on-call"
    else:
        state.decision = "Restart service"

    return state
