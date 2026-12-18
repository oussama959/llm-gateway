from typing import Literal
from pydantic import BaseModel, Field

class Ticket(BaseModel):
    category: Literal["billing", "technical", "shipping", "other"] = Field(
        description="billing = payments, charges, refunds; shipping = orders and delivery; "
                    "technical = bugs or app problems; other = anything else")
    urgency: Literal["low", "medium", "high"] = Field(
        description="high = money lost or customer angry; medium = waiting for an order "
                    "or a bug; low = simple question")
    needs_human: bool = Field(
        description="true ONLY if the customer is angry, asks for a person, or lost money")
    summary: str = Field(
        description="One short neutral sentence. NEVER add facts that are not in the message.")