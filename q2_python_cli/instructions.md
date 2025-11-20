# Question 2: Crypto Arbitrage Trading Bot CLI

## Overview

This CLI application simulates a cryptocurrency arbitrage trading bot that exploits price differences between two trading venues (VenueA and VenueB). The bot monitors real-time price feeds and executes profitable arbitrage trades.

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Database**
   ```bash
   python setup_db.py
   ```
   This creates the database with initial capital of $1000.

3. **Generate Sample Data** (Recommended for testing)
   ```bash
   python generate_data.py
   ```
   This generates:
   - Synthetic price feeds for ETH and BTC across both venues
   - Simulated arbitrage opportunities (price spreads)
   - Sample historical trades

## Usage

<!-- START_STUDENT_VARIATION -->
### Check Current Prices
```bash
python cli/main.py prices --asset ETH
```
Displays current prices at both venues and the spread percentage.

### Check for Arbitrage Opportunities
```bash
python cli/main.py check --asset ETH --min-spread 0.5
```
Checks if there's a profitable arbitrage opportunity (minimum 0.5% spread).

### Execute Arbitrage Trade
```bash
python cli/main.py execute --asset ETH --quantity 0.5 --min-spread 0.5
```
Automatically executes a buy-low-sell-high arbitrage trade if opportunity exists.

### View Current Capital
```bash
python cli/main.py capital
```
Displays your current trading capital balance.

### View Trade History
```bash
python cli/main.py history --limit 20
```
Shows recent trade pairs with profit/loss for each.

### Daily Summary & P/L
```bash
python cli/main.py summary
```
Displays comprehensive daily trading summary including:
- Total trade pairs executed
- Initial vs current capital
- Total profit/loss
- Return percentage
<!-- END_STUDENT_VARIATION -->

## Features

- **Dual Venue Price Monitoring**: Fetches prices from two simulated trading venues
- **Spread Calculation**: Automatically calculates price differences and spreads
- **Arbitrage Detection**: Identifies profitable trading opportunities
- **Automated Trade Execution**: Executes buy-low-sell-high strategy
- **Capital Management**: Tracks available capital and validates trade feasibility
- **Profit Tracking**: Logs profit/loss for each trade pair
- **Daily P/L Summary**: Provides comprehensive performance metrics
- **Comprehensive Logging**: All operations logged to `crypto_arb_trading.log` and database

## Arbitrage Strategy

The bot implements a simple arbitrage strategy:

1. **Monitor Prices**: Continuously fetches prices from VenueA and VenueB
2. **Calculate Spread**: Determines price difference between venues
3. **Identify Opportunity**: Checks if spread exceeds minimum profitable threshold
4. **Execute Trade**:
   - Buy asset at lower-priced venue
   - Sell same asset at higher-priced venue
   - Profit = (Sell Price - Buy Price) × Quantity
5. **Update Capital**: Adds profit to available balance

**Trading Strategy Parameters:**
- Minimum spread threshold: 0.5% (configurable)
- Initial capital: $1,000
- Asset precision: 4 decimal places

## Database Schema

The system uses SQLite with three main tables:

### 1. `price_feeds`
Stores real-time price data from trading venues.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| venue | TEXT | Trading venue (VenueA/VenueB) |
| asset | TEXT | Asset symbol (ETH/BTC) |
| price | REAL | Current price in USD |
| timestamp | TEXT | ISO format timestamp |

**Index**: `(venue, asset, timestamp)` for fast price lookups

### 2. `trades`
Records all executed trades.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| asset | TEXT | Asset traded |
| quantity | REAL | Amount traded |
| price | REAL | Execution price |
| action | TEXT | BUY or SELL |
| venue | TEXT | Execution venue |
| timestamp | TEXT | Trade timestamp |
| profit | REAL | Profit from trade pair (0 for BUY) |

**Index**: `timestamp` for chronological queries

### 3. `capital`
Tracks capital balance over time.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| balance | REAL | Current capital balance |
| timestamp | TEXT | Update timestamp |

## Simulation Characteristics

The synthetic data generator creates realistic scenarios:

- **Price Volatility**: ±2% random walk for base prices
- **Venue Spreads**: ±1% variation per venue
- **Arbitrage Frequency**: ~30% of price updates create opportunities
- **Spread Range**: 0.5% to 2% when opportunities exist
- **Time Window**: 8-hour simulation period
- **Update Frequency**: 5-minute intervals

## Example Workflow

```bash
# 1. Set up the system
python setup_db.py
python generate_data.py

# 2. Check current market conditions
python cli/main.py prices

# 3. Look for opportunities
python cli/main.py check

# 4. Execute profitable trade
python cli/main.py execute --asset ETH --quantity 1.0

# 5. Review results
python cli/main.py summary
python cli/main.py history
```

## Logging

All activities are logged to `crypto_arb_trading.log`:
- Price fetches
- Opportunity detection
- Trade execution
- Errors and warnings

## Extension Ideas

Students can extend this template by:
- Adding more trading venues
- Implementing different arbitrage strategies
- Adding transaction fees and slippage
- Creating automated trading loops
- Adding risk management rules
- Implementing time-window restrictions (e.g., trading hours)
- Adding more cryptocurrencies
- Creating visualization of P/L over time
