from langgraph.graph import StateGraph, END
from state import IncidentState

from agents.signal_intake import signal_intake_agent
from agents.anomaly_reasoning import anomaly_reasoning_agent
from agents.dependency_analysis import dependency_analysis_agent
from agents.decision_agent import decision_agent
from agents.explanation_agent import explanation_agent
from agents.legacy_rules import legacy_rule_agent


def route_after_anomaly(state: IncidentState):
    if not state.is_incident:
        return "explanation"

    if state.severity == "high":
        return "dependency_analysis"

    return "decision"


def build_graph():
    graph = StateGraph(IncidentState)

    graph.add_node("signal_intake", signal_intake_agent)
    graph.add_node("anomaly_reasoning", anomaly_reasoning_agent)
    graph.add_node("dependency_analysis", dependency_analysis_agent)
    graph.add_node("decision", decision_agent)
    graph.add_node("explanation", explanation_agent)
    graph.add_node("legacy_rules", legacy_rule_agent)

    graph.set_entry_point("signal_intake")

    graph.add_edge("signal_intake", "anomaly_reasoning")
    graph.add_edge("anomaly_reasoning", "legacy_rules")


    # ⭐ CONDITIONAL ROUTING ⭐
    graph.add_conditional_edges(
    "legacy_rules",
    route_after_anomaly,
    {
        "dependency_analysis": "dependency_analysis",
        "decision": "decision",
        "explanation": "explanation",
    },
)


    graph.add_edge("dependency_analysis", "decision")
    graph.add_edge("decision", "explanation")
    graph.add_edge("explanation", END)

    return graph.compile()
