import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).parent / 'arb_trading.db'

# START_STUDENT_VARIATION
ASSETS = ['ETH', 'BTC']
VENUES = ['VenueA', 'VenueB']

# Base prices for assets
BASE_PRICES = {
    'ETH': 2000.0,
    'BTC': 45000.0
}

def generate_price_feeds(num_entries=100):
    """
    Generate synthetic price feed data for two trading venues.
    Simulates price differences between venues to create arbitrage opportunities.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    base_time = datetime.now() - timedelta(hours=8)
    
    for i in range(num_entries):
        timestamp = (base_time + timedelta(minutes=i * 5)).isoformat()
        
        for asset in ASSETS:
            base_price = BASE_PRICES[asset]
            
            # Add some random walk to base price
            price_variation = random.uniform(-0.02, 0.02)
            current_base = base_price * (1 + price_variation)
            
            # VenueA price
            venue_a_variation = random.uniform(-0.01, 0.01)
            venue_a_price = round(current_base * (1 + venue_a_variation), 2)
            
            # VenueB price - occasionally create arbitrage opportunities
            if random.random() < 0.3:  # 30% chance of arbitrage opportunity
                # Create a spread
                spread = random.uniform(0.005, 0.02)  # 0.5% to 2% spread
                venue_b_price = round(current_base * (1 + spread if random.random() > 0.5 else 1 - spread), 2)
            else:
                venue_b_variation = random.uniform(-0.01, 0.01)
                venue_b_price = round(current_base * (1 + venue_b_variation), 2)
            
            # Insert prices
            cursor.execute(
                """INSERT INTO price_feeds (venue, asset, price, timestamp)
                   VALUES (?, ?, ?, ?)""",
                ('VenueA', asset, venue_a_price, timestamp)
            )
            
            cursor.execute(
                """INSERT INTO price_feeds (venue, asset, price, timestamp)
                   VALUES (?, ?, ?, ?)""",
                ('VenueB', asset, venue_b_price, timestamp)
            )
    
    conn.commit()
    conn.close()
    print(f"✓ Generated {num_entries * len(ASSETS) * len(VENUES)} price feed entries")
    print(f"✓ Assets: {', '.join(ASSETS)}")
    print(f"✓ Venues: {', '.join(VENUES)}")

def generate_sample_trades(num_trades=10):
    """Generate some sample trades for demonstration."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    base_time = datetime.now() - timedelta(hours=4)
    
    for i in range(num_trades):
        asset = random.choice(ASSETS)
        quantity = round(random.uniform(0.1, 2.0), 4)
        
        # Simulate buy and sell pair
        buy_venue = random.choice(VENUES)
        sell_venue = 'VenueB' if buy_venue == 'VenueA' else 'VenueA'
        
        buy_price = round(BASE_PRICES[asset] * random.uniform(0.95, 1.05), 2)
        sell_price = round(buy_price * random.uniform(1.005, 1.02), 2)  # Slight profit
        
        profit = round((sell_price - buy_price) * quantity, 2)
        timestamp = (base_time + timedelta(minutes=i * 30)).isoformat()
        
        # Insert buy trade
        cursor.execute(
            """INSERT INTO trades (asset, quantity, price, action, venue, timestamp, profit)
               VALUES (?, ?, ?, 'BUY', ?, ?, 0)""",
            (asset, quantity, buy_price, buy_venue, timestamp)
        )
        
        # Insert sell trade
        cursor.execute(
            """INSERT INTO trades (asset, quantity, price, action, venue, timestamp, profit)
               VALUES (?, ?, ?, 'SELL', ?, ?, ?)""",
            (asset, quantity, sell_price, sell_venue, timestamp, profit)
        )
    
    conn.commit()
    conn.close()
    print(f"✓ Generated {num_trades} sample trade pairs")
# END_STUDENT_VARIATION

if __name__ == '__main__':
    print("Generating synthetic arbitrage trading data...")
    generate_price_feeds(100)
    generate_sample_trades(10)
    print("✓ Data generation complete!")
