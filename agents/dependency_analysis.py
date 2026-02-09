def dependency_analysis_agent(state):
    if not state.is_incident:
        return state

    # Fake service graph (later dynamic)
    state.impacted_services = [
        "payment-service",
        "order-service",
        "notification-service"
    ]
    return state
