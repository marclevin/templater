from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

# START_STUDENT_VARIATION
class ExpenseCreate(BaseModel):
    """Schema for creating a new expense."""
    expense_date: str = Field(..., description="Date in YYYY-MM-DD format")
    expense_item: str = Field(..., min_length=1, max_length=200, description="Expense item name")
    expense_category: str = Field(..., min_length=1, max_length=100, description="Expense category")
    expense_amount: float = Field(..., gt=0, description="Expense amount (must be positive)")
    
    @field_validator('expense_date')
    @classmethod
    def validate_date_format(cls, v: str) -> str:
        """Validate date is in YYYY-MM-DD format."""
        try:
            datetime.strptime(v, '%Y-%m-%d')
            return v
        except ValueError:
            raise ValueError('Date must be in YYYY-MM-DD format')
    
    @field_validator('expense_amount')
    @classmethod
    def validate_positive_amount(cls, v: float) -> float:
        """Ensure amount is positive."""
        if v <= 0:
            raise ValueError('Amount must be greater than zero')
        return round(v, 2)

class ExpenseResponse(BaseModel):
    """Schema for expense response."""
    id: int
    expense_date: str
    expense_item: str
    expense_category: str
    expense_amount: float
    created_at: str
    
    class Config:
        from_attributes = True

class ExpenseQuery(BaseModel):
    """Schema for querying expenses."""
    start_date: Optional[str] = Field(None, description="Start date filter (YYYY-MM-DD)")
    end_date: Optional[str] = Field(None, description="End date filter (YYYY-MM-DD)")
    category: Optional[str] = Field(None, description="Category filter")
    
    @field_validator('start_date', 'end_date')
    @classmethod
    def validate_date_format(cls, v: Optional[str]) -> Optional[str]:
        """Validate date is in YYYY-MM-DD format if provided."""
        if v is None:
            return v
        try:
            datetime.strptime(v, '%Y-%m-%d')
            return v
        except ValueError:
            raise ValueError('Date must be in YYYY-MM-DD format')

class ErrorResponse(BaseModel):
    """Schema for error responses."""
    error: str
    detail: Optional[str] = None
# END_STUDENT_VARIATION
