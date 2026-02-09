from exception_hook import LAST_EXCEPTION
import time

def signal_intake_agent(state):
    """
    Ingest real runtime exceptions or fallback to raw signal.
    """

    if LAST_EXCEPTION:
        state.raw_signal = LAST_EXCEPTION

    text = state.raw_signal.lower()

    normalized = {
        "source": "local-python-app",
        "timestamp": time.time(),
        "error_rate": 0,
        "type": "info",
    }

    if "traceback" in text or "error" in text or "exception" in text:
        normalized["type"] = "runtime_exception"
        normalized["error_rate"] = 100

    elif "timeout" in text:
        normalized["type"] = "timeout"
        normalized["error_rate"] = 40

    state.normalized_signal = normalized
    return state
