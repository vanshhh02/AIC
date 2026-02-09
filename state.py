from typing import Optional, Dict, Any, List
from pydantic import BaseModel


class IncidentState(BaseModel):
    raw_signal: str
    normalized_signal: Optional[Dict[str, Any]] = None

    is_incident: Optional[bool] = None
    severity: Optional[str] = None

    rule_override: Optional[bool] = False
    rule_reason: Optional[str] = None

    confidence: Optional[float] = None
    disagreement: Optional[bool] = False

    impacted_services: Optional[List[str]] = None
    decision: Optional[str] = None
    explanation: Optional[str] = None
