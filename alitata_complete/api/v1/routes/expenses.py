"""Expenses API with AI categorization"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal

router = APIRouter()


class ExpenseCreate(BaseModel):
    """Request model for creating expense."""
    amount: float = Field(..., gt=0, description="Expense amount (must be positive)")
    category: Optional[str] = Field(None, description="Category (auto-detected if not provided)")
    description: Optional[str] = Field(None, description="Expense description")
    
    class Config:
        schema_extra = {
            "example": {
                "amount": 50.00,
                "description": "Lunch at Whole Foods"
            }
        }


class ExpenseResponse(BaseModel):
    """Response model for expense."""
    id: str
    user_id: str
    amount: float
    category: str
    description: Optional[str]
    date: str
    created_at: str


@app.post("/", response_model=ExpenseResponse, summary="Create Expense")
async def create_expense(expense: ExpenseCreate):
    """
    Create new expense with AI auto-categorization.
    
    If category is not provided, the system uses AI (Llama 70B by default)
    to automatically categorize based on the description.
    
    Categories:
    - food
    - transport
    - shopping
    - entertainment
    - utilities
    - health
    - education
    - housing
    - other
    """
    
    from core.modules.v1.expense_manager import ExpenseManager
    
    try:
        manager = ExpenseManager()
        result = await manager.create_expense(
            user_id="user_123",
            amount=Decimal(str(expense.amount)),
            category=expense.category,
            description=expense.description
        )
        return result
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")


@app.get("/{expense_id}", response_model=ExpenseResponse, summary="Get Expense")
async def get_expense(expense_id: str):
    """Get expense by ID."""
    # In real app, query database
    return {
        "id": expense_id,
        "user_id": "user_123",
        "amount": 50.0,
        "category": "food",
        "description": "Sample expense",
        "date": "2025-01-12",
        "created_at": "2025-01-12T10:00:00"
    }


@app.get("/", summary="List Expenses")
async def list_expenses(limit: int = 50):
    """List all expenses."""
    # In real app, query database
    return {
        "expenses": [],
        "total": 0,
        "limit": limit
    }
