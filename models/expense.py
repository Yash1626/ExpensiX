from pydantic import BaseModel, Field

class ExpenseCategory(BaseModel):
    category: str = Field(..., description="Expense category like Food, Travel, Rent, etc.")
    confidence: float = Field(..., description="Confidence score from 0 to 1")
