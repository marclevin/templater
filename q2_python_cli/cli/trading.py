import sqlite3
from datetime import datetime
import logging

def get_db_connection(db_path):
    """Create and return a database connection."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

# START_STUDENT_VARIATION
def get_venue_price(db_path, venue_name, asset='ETH'):
    """
    Fetch current price from a trading venue.
    
    Args:
        db_path: Path to database
        venue_name: Name of the trading venue
        asset: Asset symbol (default: ETH)
    
    Returns:
        float: Current price or None if unavailable
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            """SELECT price FROM price_feeds 
               WHERE venue = ? AND asset = ? 
               ORDER BY timestamp DESC LIMIT 1""",
            (venue_name, asset)
        )
        result = cursor.fetchone()
        return result['price'] if result else None
    finally:
        conn.close()

def get_price_spread(db_path, asset='ETH'):
    """
    Calculate price spread between two venues.
    
    Returns:
        dict: Venue prices and spread information
    """
    venue1_price = get_venue_price(db_path, 'VenueA', asset)
    venue2_price = get_venue_price(db_path, 'VenueB', asset)
    
    if not venue1_price or not venue2_price:
        return None
    
    spread = abs(venue1_price - venue2_price)
    spread_pct = (spread / min(venue1_price, venue2_price)) * 100
    
    return {
        'venue_a_price': venue1_price,
        'venue_b_price': venue2_price,
        'spread': spread,
        'spread_pct': spread_pct,
        'buy_venue': 'VenueA' if venue1_price < venue2_price else 'VenueB',
        'sell_venue': 'VenueB' if venue1_price < venue2_price else 'VenueA'
    }

def get_capital(db_path):
    """Get current available capital."""
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT balance FROM capital ORDER BY id DESC LIMIT 1")
        result = cursor.fetchone()
        return result['balance'] if result else 0.0
    finally:
        conn.close()

def update_capital(db_path, new_balance):
    """Update capital balance."""
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO capital (balance, timestamp) VALUES (?, ?)",
            (new_balance, datetime.now().isoformat())
        )
        conn.commit()
    finally:
        conn.close()

def execute_arbitrage_trade(db_path, asset, quantity, buy_price, sell_price, buy_venue, sell_venue):
    """
    Execute an arbitrage trade (buy low, sell high).
    
    Args:
        db_path: Path to database
        asset: Asset symbol (e.g., ETH)
        quantity: Quantity to trade
        buy_price: Price at buy venue
        sell_price: Price at sell venue
        buy_venue: Venue to buy from
        sell_venue: Venue to sell at
    
    Returns:
        dict: Trade result with profit/loss
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    try:
        # Calculate costs and profit
        buy_cost = quantity * buy_price
        sell_revenue = quantity * sell_price
        profit = sell_revenue - buy_cost
        
        # Check capital
        current_capital = get_capital(db_path)
        if current_capital < buy_cost:
            return {
                'success': False,
                'error': f'Insufficient capital. Need ${buy_cost:.2f}, have ${current_capital:.2f}'
            }
        
        # Record buy transaction
        cursor.execute(
            """INSERT INTO trades (asset, quantity, price, action, venue, timestamp, profit)
               VALUES (?, ?, ?, 'BUY', ?, ?, 0)""",
            (asset, quantity, buy_price, buy_venue, datetime.now().isoformat())
        )
        
        # Record sell transaction
        cursor.execute(
            """INSERT INTO trades (asset, quantity, price, action, venue, timestamp, profit)
               VALUES (?, ?, ?, 'SELL', ?, ?, ?)""",
            (asset, quantity, sell_price, sell_venue, datetime.now().isoformat(), profit)
        )
        
        # Update capital
        new_balance = current_capital + profit
        cursor.execute(
            "INSERT INTO capital (balance, timestamp) VALUES (?, ?)",
            (new_balance, datetime.now().isoformat())
        )
        
        conn.commit()
        
        logging.info(f"Arbitrage executed: BUY {quantity} {asset} at ${buy_price} ({buy_venue}), "
                    f"SELL at ${sell_price} ({sell_venue}), Profit: ${profit:.2f}")
        
        return {
            'success': True,
            'profit': profit,
            'new_balance': new_balance
        }
    
    except Exception as e:
        conn.rollback()
        logging.error(f"Arbitrage execution error: {e}")
        return {
            'success': False,
            'error': str(e)
        }
    finally:
        conn.close()

def check_arbitrage_opportunity(db_path, min_spread_pct=0.5):
    """
    Check if there's a profitable arbitrage opportunity.
    
    Args:
        db_path: Path to database
        min_spread_pct: Minimum spread percentage to consider profitable
    
    Returns:
        dict: Opportunity details or None
    """
    spread_info = get_price_spread(db_path)
    
    if not spread_info:
        return None
    
    if spread_info['spread_pct'] >= min_spread_pct:
        return {
            'opportunity': True,
            'buy_venue': spread_info['buy_venue'],
            'sell_venue': spread_info['sell_venue'],
            'buy_price': spread_info['venue_a_price'] if spread_info['buy_venue'] == 'VenueA' else spread_info['venue_b_price'],
            'sell_price': spread_info['venue_b_price'] if spread_info['sell_venue'] == 'VenueB' else spread_info['venue_a_price'],
            'spread_pct': spread_info['spread_pct']
        }
    
    return None

def get_daily_summary(db_path):
    """
    Get summary of today's trades and P/L.
    
    Returns:
        dict: Summary statistics
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    try:
        today = datetime.now().date().isoformat()
        
        cursor.execute(
            """SELECT 
                COUNT(*)/2 as trade_pairs,
                SUM(profit) as total_profit
               FROM trades 
               WHERE DATE(timestamp) = ? AND action = 'SELL'""",
            (today,)
        )
        
        result = cursor.fetchone()
        
        initial_capital = 1000.0  # This could be fetched from config
        current_capital = get_capital(db_path)
        
        return {
            'trade_pairs': int(result['trade_pairs'] or 0),
            'total_profit': result['total_profit'] or 0.0,
            'initial_capital': initial_capital,
            'current_capital': current_capital,
            'return_pct': ((current_capital - initial_capital) / initial_capital * 100) if current_capital else 0
        }
    
    finally:
        conn.close()

def get_trade_history(db_path, limit=20):
    """
    Get recent trade history.
    
    Args:
        db_path: Path to database
        limit: Number of trades to retrieve
    
    Returns:
        list: Recent trades
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            """SELECT timestamp, asset, action, quantity, price, venue, profit
               FROM trades
               ORDER BY timestamp DESC
               LIMIT ?""",
            (limit,)
        )
        
        trades = []
        for row in cursor.fetchall():
            trades.append([
                row['timestamp'][:19],
                row['asset'],
                row['action'],
                f"{row['quantity']:.4f}",
                f"${row['price']:.2f}",
                row['venue'],
                f"${row['profit']:.2f}" if row['profit'] else '-'
            ])
        
        return trades
    
    finally:
        conn.close()
# END_STUDENT_VARIATION
