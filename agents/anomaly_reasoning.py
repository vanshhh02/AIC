from llm import llm

def anomaly_reasoning_agent(state):
    prompt = f"""
    You are a senior SRE AI.

    Signal:
    {state.normalized_signal}

    Decide:
    - is_incident (true/false)
    - severity (low/medium/high)
    - confidence (0.0 to 1.0)

    Respond ONLY in JSON.
    """

    response = llm.invoke([
        {"role": "system", "content": "You analyze production anomalies."},
        {"role": "user", "content": prompt}
    ]).lower()

    state.is_incident = "true" in response
    state.confidence = 0.9 if "high" in response else 0.6

    if "high" in response:
        state.severity = "high"
    elif "medium" in response:
        state.severity = "medium"
    else:
        state.severity = "low"

    return state
