# Question 3: Expense Tracker API (FastAPI)

## Overview

This FastAPI application provides a simple REST API for tracking personal expenses. It prevents duplicate entries and offers flexible filtering capabilities for viewing expense data.

## Features

- **POST /track_expense** - Track new expenses with validation
- **GET /view_expense_data** - View expenses with date and category filters
- **Duplicate Prevention** - Unique constraint on (expense_item, expense_date)
- **Graceful Error Handling** - Detailed error messages for all failure scenarios
- **Date Validation** - YYYY-MM-DD format enforcement
- **Amount Validation** - Ensures positive amounts
- **SQLite Database** - Simple, file-based storage

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Initialize Database

The database is automatically initialized when you start the server, but you can also initialize it manually:

```bash
python database.py
```

This creates `expense_tracker.db` with the expenses table.

### 3. Generate Sample Data (Optional)

```bash
# Start server first to create database
python main.py

# In another terminal, generate sample data
python generate_data.py
```

This creates 20 sample expenses between 2025-01-01 and 2025-05-31 across categories: food, transport, and rent.

### 4. Start the API Server

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

## API Endpoints

<!-- START_STUDENT_VARIATION -->
### POST /track_expense

Track a new expense.

**Request Body:**
```json
{
  "expense_date": "2025-01-15",
  "expense_item": "Grocery Store",
  "expense_category": "food",
  "expense_amount": 85.50
}
```

**Required Fields:**
- `expense_date` (string): Date in YYYY-MM-DD format
- `expense_item` (string): Name of expense item (1-200 characters)
- `expense_category` (string): Category (1-100 characters)
- `expense_amount` (number): Amount spent (must be positive)

**Success Response (201):**
```json
{
  "message": "Expense tracked successfully",
  "expense_id": 1,
  "expense": {
    "expense_date": "2025-01-15",
    "expense_item": "Grocery Store",
    "expense_category": "food",
    "expense_amount": 85.50
  }
}
```

**Error Response (400 - Duplicate):**
```json
{
  "detail": "Expense already exists: 'Grocery Store' on 2025-01-15. Duplicate expenses with the same item name and date are not allowed."
}
```

**Error Response (422 - Validation):**
```json
{
  "detail": [
    {
      "loc": ["body", "expense_date"],
      "msg": "Date must be in YYYY-MM-DD format",
      "type": "value_error"
    }
  ]
}
```

### GET /view_expense_data

View tracked expenses with optional filters.

**Query Parameters:**
- `start_date` (optional): Filter from this date (YYYY-MM-DD)
- `end_date` (optional): Filter until this date (YYYY-MM-DD)
- `category` (optional): Filter by category

**Example Requests:**

```bash
# View all expenses
GET /view_expense_data

# Filter by date range
GET /view_expense_data?start_date=2025-01-01&end_date=2025-01-31

# Filter by category
GET /view_expense_data?category=food

# Combined filters
GET /view_expense_data?start_date=2025-01-01&end_date=2025-03-31&category=transport
```

**Success Response (200):**
```json
{
  "count": 5,
  "total_amount": 425.75,
  "average_amount": 85.15,
  "filters": {
    "start_date": "2025-01-01",
    "end_date": "2025-01-31",
    "category": "food"
  },
  "expenses": [
    {
      "id": 1,
      "expense_date": "2025-01-15",
      "expense_item": "Grocery Store",
      "expense_category": "food",
      "expense_amount": 85.50,
      "created_at": "2025-01-15 10:30:00"
    },
    {
      "id": 2,
      "expense_date": "2025-01-10",
      "expense_item": "Restaurant",
      "expense_category": "food",
      "expense_amount": 45.25,
      "created_at": "2025-01-10 14:20:00"
    }
  ]
}
```

**Error Response (400 - Invalid Date):**
```json
{
  "detail": "Invalid start_date format. Use YYYY-MM-DD"
}
```

### GET /categories

Get list of all unique expense categories.

**Success Response (200):**
```json
["food", "rent", "transport"]
```

### GET /

API root with welcome message and available endpoints.

**Success Response (200):**
```json
{
  "message": "Welcome to the Expense Tracker API",
  "version": "1.0.0",
  "endpoints": {
    "POST /track_expense": "Track a new expense",
    "GET /view_expense_data": "View tracked expenses with filters",
    "GET /docs": "Interactive API documentation",
    "GET /redoc": "Alternative API documentation"
  }
}
```
<!-- END_STUDENT_VARIATION -->

## Example Usage with cURL

### Track a New Expense

```bash
curl -X POST "http://localhost:8000/track_expense" \
  -H "Content-Type: application/json" \
  -d '{
    "expense_date": "2025-02-15",
    "expense_item": "Restaurant Dinner",
    "expense_category": "food",
    "expense_amount": 75.50
  }'
```

### View All Expenses

```bash
curl "http://localhost:8000/view_expense_data"
```

### View Expenses with Filters

```bash
# Filter by date range
curl "http://localhost:8000/view_expense_data?start_date=2025-01-01&end_date=2025-01-31"

# Filter by category
curl "http://localhost:8000/view_expense_data?category=food"

# Combined filters
curl "http://localhost:8000/view_expense_data?start_date=2025-01-01&end_date=2025-03-31&category=transport"
```

### Get All Categories

```bash
curl "http://localhost:8000/categories"
```

## Example Usage with Python Requests

```python
import requests

BASE_URL = "http://localhost:8000"

# Track an expense
response = requests.post(f"{BASE_URL}/track_expense", json={
    "expense_date": "2025-02-15",
    "expense_item": "Coffee Shop",
    "expense_category": "food",
    "expense_amount": 5.50
})
print(response.json())

# View expenses
response = requests.get(f"{BASE_URL}/view_expense_data", params={
    "start_date": "2025-01-01",
    "end_date": "2025-12-31",
    "category": "food"
})
print(response.json())
```

## Database Schema

### expenses Table

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique expense ID |
| expense_date | TEXT | NOT NULL | Date in YYYY-MM-DD format |
| expense_item | TEXT | NOT NULL | Name of expense item |
| expense_category | TEXT | NOT NULL | Expense category |
| expense_amount | REAL | NOT NULL | Expense amount |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Record creation time |

**Constraints:**
- UNIQUE(expense_date, expense_item) - Prevents duplicate expenses

**Indexes:**
- idx_date_category ON (expense_date, expense_category) - Optimizes filtered queries

## Interactive API Documentation

FastAPI automatically generates interactive documentation:

1. **Swagger UI**: http://localhost:8000/docs
   - Try out API endpoints directly in the browser
   - See request/response schemas
   - Test with different parameters

2. **ReDoc**: http://localhost:8000/redoc
   - Alternative, clean documentation layout
   - Great for reading and understanding the API

## Error Handling

The API provides detailed error messages for common scenarios:

### Validation Errors (422)
- Invalid date format
- Negative or zero amounts
- Missing required fields
- Field length violations

### Duplicate Errors (400)
- Attempting to create expense with existing (item, date) combination

### Server Errors (500)
- Database connection issues
- Unexpected errors with detailed messages

## Project Structure

```
q3_fast_api/
├── main.py              # FastAPI application and endpoints
├── database.py          # SQLite database setup and connection management
├── models.py            # Pydantic models for request/response validation
├── generate_data.py     # Script to generate sample expense data
├── requirements.txt     # Python dependencies
├── instructions.md      # This file
└── expense_tracker.db   # SQLite database (created at runtime)
```

## Extension Ideas

Students can extend this template by:
- Adding user authentication (JWT tokens)
- Implementing budget limits per category
- Adding monthly/yearly summaries
- Creating expense tags or notes
- Implementing recurring expenses
- Adding CSV/Excel export functionality
- Creating data visualizations
- Adding expense categories management endpoints
- Implementing soft deletes
- Adding expense update/delete endpoints
- Creating spending analytics and trends
- Adding receipt file uploads

## Testing

You can test the API using:

1. **Interactive Docs** (Easiest):
   - Go to http://localhost:8000/docs
   - Click on an endpoint
   - Click "Try it out"
   - Fill in parameters and click "Execute"

2. **cURL** (Command line):
   - See examples above

3. **Python requests**:
   - See example code above

4. **Postman or Insomnia**:
   - Import endpoints and test interactively

## Troubleshooting

### Database not found
**Error**: `Database not found!`
**Solution**: Start the server first to initialize the database:
```bash
python main.py
```

### Port already in use
**Error**: `[Errno 98] Address already in use`
**Solution**: Either stop the other process or use a different port:
```bash
uvicorn main:app --port 8001
```

### Import errors
**Error**: `ModuleNotFoundError`
**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

## Development Tips

- Use the interactive docs at `/docs` for quick testing
- Check `expense_tracker.db` with SQLite browser tools
- Use `--reload` flag for auto-restart during development:
  ```bash
  uvicorn main:app --reload
  ```
- Enable debug mode for detailed error traces (already enabled by default in FastAPI)

## Notes

- All dates must be in YYYY-MM-DD format
- Amounts are rounded to 2 decimal places
- Duplicate prevention is enforced at the database level
- The API uses SQLite for simplicity - easy to upgrade to PostgreSQL/MySQL later
- All validation is handled by Pydantic models
- Error responses follow FastAPI conventions
