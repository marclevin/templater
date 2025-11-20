import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / 'arb_trading.db'
INITIAL_CAPITAL = 1000.0

def setup_database():
    """Initialize the arbitrage trading database with required tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # START_STUDENT_VARIATION
    # Table for price feeds from different venues
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS price_feeds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            venue TEXT NOT NULL,
            asset TEXT NOT NULL,
            price REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_venue_asset ON price_feeds(venue, asset, timestamp)
    """)
    
    # Table for executed trades
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset TEXT NOT NULL,
            quantity REAL NOT NULL,
            price REAL NOT NULL,
            action TEXT NOT NULL CHECK(action IN ('BUY', 'SELL')),
            venue TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            profit REAL DEFAULT 0
        )
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_timestamp ON trades(timestamp)
    """)
    
    # Table for capital tracking
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS capital (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            balance REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    
    # Initialize with starting capital
    cursor.execute(
        "INSERT INTO capital (balance, timestamp) VALUES (?, ?)",
        (INITIAL_CAPITAL, datetime.now().isoformat())
    )
    # END_STUDENT_VARIATION
    
    conn.commit()
    conn.close()
    print(f"✓ Database initialized successfully at {DB_PATH}")
    print(f"✓ Initial capital set to ${INITIAL_CAPITAL:.2f}")

if __name__ == '__main__':
    setup_database()
