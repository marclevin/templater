import click
from pathlib import Path
from tabulate import tabulate
from trading import (
    get_price_spread, check_arbitrage_opportunity,
    execute_arbitrage_trade, get_capital, get_daily_summary, get_trade_history
)
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('crypto_arb_trading.log'),
        logging.StreamHandler()
    ]
)

DB_PATH = Path(__file__).parent.parent / 'arb_trading.db'

@click.group()
def cli():
    """Crypto Arbitrage Trading CLI - Exploit price differences across venues."""
    pass

# START_STUDENT_VARIATION
@cli.command()
@click.option('--asset', default='ETH', help='Asset symbol (default: ETH)')
def prices(asset):
    """Fetch current prices from both trading venues."""
    try:
        spread_info = get_price_spread(DB_PATH, asset)
        
        if not spread_info:
            click.echo(click.style("✗ Unable to fetch prices", fg='red'))
            return
        
        click.echo("\n" + "=" * 50)
        click.echo(f"CURRENT PRICES - {asset}/USD")
        click.echo("=" * 50)
        click.echo(f"Venue A: ${spread_info['venue_a_price']:.2f}")
        click.echo(f"Venue B: ${spread_info['venue_b_price']:.2f}")
        click.echo(f"Spread:  ${spread_info['spread']:.2f} ({spread_info['spread_pct']:.2f}%)")
        click.echo("=" * 50 + "\n")
        
    except Exception as e:
        logging.error(f"Failed to fetch prices: {e}")
        click.echo(click.style(f"Error: {e}", fg='red'))

@cli.command()
@click.option('--asset', default='ETH', help='Asset symbol')
@click.option('--min-spread', default=0.5, type=float, help='Minimum spread % to consider')
def check(asset, min_spread):
    """Check for arbitrage opportunities."""
    try:
        opportunity = check_arbitrage_opportunity(DB_PATH, min_spread)
        
        if opportunity:
            click.echo(click.style("\n✓ ARBITRAGE OPPORTUNITY DETECTED!", fg='green'))
            click.echo(f"Buy at {opportunity['buy_venue']}: ${opportunity['buy_price']:.2f}")
            click.echo(f"Sell at {opportunity['sell_venue']}: ${opportunity['sell_price']:.2f}")
            click.echo(f"Spread: {opportunity['spread_pct']:.2f}%")
        else:
            click.echo(click.style("✗ No profitable opportunity at this time", fg='yellow'))
            
    except Exception as e:
        logging.error(f"Opportunity check failed: {e}")
        click.echo(click.style(f"Error: {e}", fg='red'))

@cli.command()
@click.option('--asset', default='ETH', help='Asset symbol')
@click.option('--quantity', required=True, type=float, help='Quantity to trade')
@click.option('--min-spread', default=0.5, type=float, help='Minimum profitable spread %')
def execute(asset, quantity, min_spread):
    """Execute an arbitrage trade if opportunity exists."""
    try:
        opportunity = check_arbitrage_opportunity(DB_PATH, min_spread)
        
        if not opportunity:
            click.echo(click.style("✗ No arbitrage opportunity available", fg='yellow'))
            return
        
        result = execute_arbitrage_trade(
            DB_PATH, 
            asset, 
            quantity,
            opportunity['buy_price'],
            opportunity['sell_price'],
            opportunity['buy_venue'],
            opportunity['sell_venue']
        )
        
        if result['success']:
            click.echo(click.style("\n✓ Arbitrage trade executed successfully!", fg='green'))
            click.echo(f"Bought {quantity} {asset} at ${opportunity['buy_price']:.2f} ({opportunity['buy_venue']})")
            click.echo(f"Sold {quantity} {asset} at ${opportunity['sell_price']:.2f} ({opportunity['sell_venue']})")
            click.echo(f"Profit: ${result['profit']:.2f}")
            click.echo(f"New Balance: ${result['new_balance']:.2f}\n")
        else:
            click.echo(click.style(f"✗ Trade failed: {result['error']}", fg='red'))
            
    except Exception as e:
        logging.error(f"Trade execution failed: {e}")
        click.echo(click.style(f"Error: {e}", fg='red'))

@cli.command()
def capital():
    """Display current trading capital."""
    try:
        balance = get_capital(DB_PATH)
        click.echo(f"\nCurrent Capital: ${balance:.2f}\n")
    except Exception as e:
        logging.error(f"Failed to fetch capital: {e}")
        click.echo(click.style(f"Error: {e}", fg='red'))

@cli.command()
@click.option('--limit', default=20, help='Number of recent trades')
def history(limit):
    """Show trade history."""
    try:
        trades = get_trade_history(DB_PATH, limit)
        if trades:
            headers = ['Timestamp', 'Asset', 'Action', 'Quantity', 'Price', 'Venue', 'Profit']
            click.echo("\n" + tabulate(trades, headers=headers, tablefmt='grid') + "\n")
        else:
            click.echo("No trade history found.")
    except Exception as e:
        logging.error(f"Failed to retrieve history: {e}")
        click.echo(click.style(f"Error: {e}", fg='red'))

@cli.command()
def summary():
    """Display daily trading summary and P/L."""
    try:
        stats = get_daily_summary(DB_PATH)
        
        click.echo("\n" + "=" * 60)
        click.echo("DAILY TRADING SUMMARY")
        click.echo("=" * 60)
        click.echo(f"Trade Pairs Executed: {stats['trade_pairs']}")
        click.echo(f"Initial Capital:      ${stats['initial_capital']:.2f}")
        click.echo(f"Current Capital:      ${stats['current_capital']:.2f}")
        click.echo(f"Total Profit/Loss:    ${stats['total_profit']:.2f}")
        click.echo(f"Return:               {stats['return_pct']:.2f}%")
        click.echo("=" * 60 + "\n")
        
        if stats['total_profit'] > 0:
            click.echo(click.style(f"✓ Profitable day! +${stats['total_profit']:.2f}", fg='green'))
        elif stats['total_profit'] < 0:
            click.echo(click.style(f"✗ Loss incurred: ${stats['total_profit']:.2f}", fg='red'))
        else:
            click.echo("No trades executed today.")
            
    except Exception as e:
        logging.error(f"Failed to generate summary: {e}")
        click.echo(click.style(f"Error: {e}", fg='red'))
# END_STUDENT_VARIATION

if __name__ == '__main__':
    cli()
