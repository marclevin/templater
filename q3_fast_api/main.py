from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from typing import List, Optional
import sqlite3
from database import init_database, get_db_connection
from models import ExpenseCreate, ExpenseResponse, ErrorResponse

# Initialize database on startup
init_database()

app = FastAPI(
    title="Expense Tracker API",
    description="API for tracking personal expenses and budgets",
    version="1.0.0"
)

# START_STUDENT_VARIATION
@app.post("/track_expense", response_model=dict, responses={
    201: {"description": "Expense tracked successfully"},
    400: {"model": ErrorResponse, "description": "Invalid request or duplicate expense"},
    500: {"model": ErrorResponse, "description": "Server error"}
})
async def track_expense(expense: ExpenseCreate):
    """
    Track a new expense.
    
    - **expense_date**: Date in YYYY-MM-DD format
    - **expense_item**: Name of the expense item
    - **expense_category**: Category of the expense
    - **expense_amount**: Amount spent (must be positive)
    
    Returns 400 error if expense with same item and date already exists.
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Try to insert the expense
            cursor.execute("""
                INSERT INTO expenses (expense_date, expense_item, expense_category, expense_amount)
                VALUES (?, ?, ?, ?)
            """, (expense.expense_date, expense.expense_item, expense.expense_category, expense.expense_amount))
            
            expense_id = cursor.lastrowid
            
            return JSONResponse(
                status_code=201,
                content={
                    "message": "Expense tracked successfully",
                    "expense_id": expense_id,
                    "expense": {
                        "expense_date": expense.expense_date,
                        "expense_item": expense.expense_item,
                        "expense_category": expense.expense_category,
                        "expense_amount": expense.expense_amount
                    }
                }
            )
    
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail=f"Expense already exists: '{expense.expense_item}' on {expense.expense_date}. "
                   "Duplicate expenses with the same item name and date are not allowed."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while tracking the expense: {str(e)}"
        )

@app.get("/view_expense_data", response_model=dict, responses={
    200: {"description": "Expenses retrieved successfully"},
    400: {"model": ErrorResponse, "description": "Invalid query parameters"},
    500: {"model": ErrorResponse, "description": "Server error"}
})
async def view_expense_data(
    start_date: Optional[str] = Query(None, description="Start date filter (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date filter (YYYY-MM-DD)"),
    category: Optional[str] = Query(None, description="Category filter")
):
    """
    View tracked expenses with optional filters.
    
    - **start_date**: Filter expenses from this date onwards (YYYY-MM-DD)
    - **end_date**: Filter expenses up to this date (YYYY-MM-DD)
    - **category**: Filter expenses by category
    
    Returns list of expenses with summary statistics.
    """
    try:
        # Validate date formats if provided
        if start_date:
            from datetime import datetime
            try:
                datetime.strptime(start_date, '%Y-%m-%d')
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid start_date format. Use YYYY-MM-DD"
                )
        
        if end_date:
            from datetime import datetime
            try:
                datetime.strptime(end_date, '%Y-%m-%d')
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid end_date format. Use YYYY-MM-DD"
                )
        
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Build query with filters
            query = "SELECT * FROM expenses WHERE 1=1"
            params = []
            
            if start_date:
                query += " AND expense_date >= ?"
                params.append(start_date)
            
            if end_date:
                query += " AND expense_date <= ?"
                params.append(end_date)
            
            if category:
                query += " AND expense_category = ?"
                params.append(category)
            
            query += " ORDER BY expense_date DESC"
            
            cursor.execute(query, params)
            rows = cursor.fetchall()
            
            # Convert to list of dicts
            expenses = []
            total_amount = 0.0
            
            for row in rows:
                expense_dict = {
                    "id": row["id"],
                    "expense_date": row["expense_date"],
                    "expense_item": row["expense_item"],
                    "expense_category": row["expense_category"],
                    "expense_amount": row["expense_amount"],
                    "created_at": row["created_at"]
                }
                expenses.append(expense_dict)
                total_amount += row["expense_amount"]
            
            return {
                "count": len(expenses),
                "total_amount": round(total_amount, 2),
                "average_amount": round(total_amount / len(expenses), 2) if expenses else 0,
                "filters": {
                    "start_date": start_date,
                    "end_date": end_date,
                    "category": category
                },
                "expenses": expenses
            }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while retrieving expenses: {str(e)}"
        )

@app.get("/", response_model=dict)
async def root():
    """API root endpoint with welcome message and available endpoints."""
    return {
        "message": "Welcome to the Expense Tracker API",
        "version": "1.0.0",
        "endpoints": {
            "POST /track_expense": "Track a new expense",
            "GET /view_expense_data": "View tracked expenses with filters",
            "GET /docs": "Interactive API documentation",
            "GET /redoc": "Alternative API documentation"
        }
    }

@app.get("/categories", response_model=List[str])
async def get_categories():
    """Get list of all unique expense categories."""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT expense_category FROM expenses ORDER BY expense_category")
            categories = [row["expense_category"] for row in cursor.fetchall()]
            return categories
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while retrieving categories: {str(e)}"
        )
# END_STUDENT_VARIATION

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
