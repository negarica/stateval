from datetime import datetime, timezone
from typing import Literal, Optional
from pydantic import BaseModel, Field

CategoryType = Literal["SUBSCRIPTION", "CANCEL", "PAYMENT", "ACCOUNT", "REFUND"]

class SupportTicketExtraction(BaseModel):
    """Structured output contract that every LLM variant must return."""
    category: CategoryType = Field(..., description="Primary support category")
    intent: str = Field(..., description="Specific customer intent label")
    urgency: Literal["low", "medium", "high"] = Field(..., description="Estimated urgency level")
    requires_refund: bool = Field(..., description="True if the customer is asking for money back")
    reasoning: str = Field(..., description="Brief one-sentence explanation grounded in the ticket")

class EvalRunRecord(BaseModel):
    """Telemetry and scoring record logged per ticket and prompt/model variant."""
    experiment_id: str
    variant_name: str
    model_name: str
    sample_id: str
    schema_valid: bool
    exact_category_match: bool
    exact_intent_match: bool
    latency_ms: float = Field(..., ge=0.0)
    prompt_tokens: int = Field(..., ge=0)
    completion_tokens: int = Field(..., ge=0)
    cost_usd: float = Field(..., ge=0.0)
    error_message: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
