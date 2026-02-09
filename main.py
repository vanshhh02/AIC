from graph import build_graph
from state import IncidentState
from metrics import IncidentMetrics

metrics = IncidentMetrics()
app = build_graph()

initial_state = IncidentState(
    raw_signal="Spike in payment failures detected"
)

final_state = app.invoke(initial_state)

print("\n=== AI INCIDENT COMMANDER ===")
print("Decision:", final_state.get("decision", "No decision produced"))

print("Confidence:", final_state["confidence"])
print("Disagreement:", final_state["disagreement"])
print("MTTR (simulated seconds):", metrics.resolution_time())
print("Explanation:", final_state["explanation"])


