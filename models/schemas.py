from pydantic import BaseModel
from typing import Any

class AnalysisResult(BaseModel):
    summary: dict[str, Any]
    numeric_analysis: dict[str, Any]
    top_performer: dict[str, Any] | None
    worst_performer: dict[str, Any] | None
    monthly_trend: list[dict[str, Any]] | None
    verdict: str