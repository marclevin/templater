import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).parent / 'expense_tracker.db'

# START_STUDENT_VARIATION
# Expense categories and sample items
CATEGORIES = {
    'food': ['Grocery Store', 'Restaurant', 'Coffee Shop', 'Fast Food', 'Bakery'],
    'transport': ['Uber', 'Gas Station', 'Public Transit', 'Parking', 'Car Wash'],
    'rent': ['Monthly Rent', 'Utilities', 'Internet', 'Maintenance Fee']
}

# Amount ranges per category
AMOUNT_RANGES = {
    'food': (10, 150),
    'transport': (5, 80),
    'rent': (500, 2000)
}

def generate_sample_expenses(count=20, start_date='2025-01-01', end_date='2025-05-31'):
    """
    Generate sample expense data.
    
    Args:
        count: Number of expenses to generate
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    date_range = (end - start).days
    
    created_count = 0
    duplicate_count = 0
    
    print(f"Generating {count} sample expenses...")
    print(f"Date range: {start_date} to {end_date}")
    print(f"Categories: {', '.join(CATEGORIES.keys())}")
    print()
    
    for i in range(count):
        # Random date within range
        random_days = random.randint(0, date_range)
        expense_date = (start + timedelta(days=random_days)).strftime('%Y-%m-%d')
        
        # Random category and item
        category = random.choice(list(CATEGORIES.keys()))
        expense_item = random.choice(CATEGORIES[category])
        
        # Random amount based on category
        amount_min, amount_max = AMOUNT_RANGES[category]
        expense_amount = round(random.uniform(amount_min, amount_max), 2)
        
        try:
            cursor.execute("""
                INSERT INTO expenses (expense_date, expense_item, expense_category, expense_amount)
                VALUES (?, ?, ?, ?)
            """, (expense_date, expense_item, category, expense_amount))
            
            created_count += 1
            print(f"✓ Created: {expense_date} | {expense_item:20s} | {category:10s} | ${expense_amount:7.2f}")
        
        except sqlite3.IntegrityError:
            # Duplicate detected (same item and date)
            duplicate_count += 1
            print(f"✗ Skipped duplicate: {expense_date} | {expense_item}")
    
    conn.commit()
    conn.close()
    
    print()
    print("=" * 70)
    print(f"✓ Successfully created {created_count} expenses")
    if duplicate_count > 0:
        print(f"  (Skipped {duplicate_count} duplicates)")
    print("=" * 70)
    
    # Show summary
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*), SUM(expense_amount) FROM expenses")
    total_count, total_amount = cursor.fetchone()
    
    print()
    print("Database Summary:")
    print(f"  Total expenses: {total_count}")
    print(f"  Total amount: ${total_amount:.2f}")
    
    print()
    print("By Category:")
    cursor.execute("""
        SELECT expense_category, COUNT(*), SUM(expense_amount)
        FROM expenses
        GROUP BY expense_category
        ORDER BY expense_category
    """)
    
    for category, count, amount in cursor.fetchall():
        print(f"  {category:12s}: {count:3d} expenses, ${amount:8.2f}")
    
    conn.close()
# END_STUDENT_VARIATION

if __name__ == '__main__':
    # Check if database exists
    if not DB_PATH.exists():
        print("Error: Database not found!")
        print("Please run the API server first to initialize the database:")
        print("  python main.py")
        print("or initialize it manually:")
        print("  python database.py")
        exit(1)
    
    generate_sample_expenses(count=20)
