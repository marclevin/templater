import click
from tabulate import tabulate
from datetime import datetime
import json
from pathlib import Path

# File to store stokvel data
DATA_FILE = Path(__file__).parent / 'stokvel_data.json'

def load_data():
    """Load stokvel data from file."""
    if DATA_FILE.exists():
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {'members': {}, 'contributions': [], 'payouts': []}

def save_data(data):
    """Save stokvel data to file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@click.group()
def cli():
    """Stokvel Management CLI - Manage contributions and payouts."""
    pass

# START_STUDENT_VARIATION
@cli.command()
@click.option('--name', required=True, help='Member name')
@click.option('--email', required=True, help='Member email')
def add_member(name, email):
    """Add a new member to the stokvel."""
    data = load_data()
    
    member_id = str(len(data['members']) + 1)
    
    if any(m['email'] == email for m in data['members'].values()):
        click.echo(click.style(f"✗ Member with email {email} already exists", fg='red'))
        return
    
    data['members'][member_id] = {
        'name': name,
        'email': email,
        'total_contributed': 0.0,
        'total_received': 0.0,
        'joined_date': datetime.now().isoformat()
    }
    
    save_data(data)
    click.echo(click.style(f"✓ Member {name} added successfully (ID: {member_id})", fg='green'))

@cli.command()
@click.option('--member-id', required=True, help='Member ID')
@click.option('--amount', required=True, type=float, help='Contribution amount')
def contribute(member_id, amount):
    """Record a member contribution."""
    data = load_data()
    
    if member_id not in data['members']:
        click.echo(click.style(f"✗ Member ID {member_id} not found", fg='red'))
        return
    
    if amount <= 0:
        click.echo(click.style("✗ Amount must be positive", fg='red'))
        return
    
    contribution = {
        'id': len(data['contributions']) + 1,
        'member_id': member_id,
        'member_name': data['members'][member_id]['name'],
        'amount': amount,
        'timestamp': datetime.now().isoformat()
    }
    
    data['contributions'].append(contribution)
    data['members'][member_id]['total_contributed'] += amount
    
    save_data(data)
    click.echo(click.style(f"✓ Contribution of ${amount:.2f} recorded for {contribution['member_name']}", fg='green'))

@cli.command()
@click.option('--member-id', required=True, help='Member ID')
@click.option('--amount', required=True, type=float, help='Payout amount')
def payout(member_id, amount):
    """Record a payout to a member."""
    data = load_data()
    
    if member_id not in data['members']:
        click.echo(click.style(f"✗ Member ID {member_id} not found", fg='red'))
        return
    
    if amount <= 0:
        click.echo(click.style("✗ Amount must be positive", fg='red'))
        return
    
    # Calculate total pool
    total_contributions = sum(c['amount'] for c in data['contributions'])
    total_payouts = sum(p['amount'] for p in data['payouts'])
    available_pool = total_contributions - total_payouts
    
    if amount > available_pool:
        click.echo(click.style(f"✗ Insufficient funds. Available: ${available_pool:.2f}", fg='red'))
        return
    
    payout_record = {
        'id': len(data['payouts']) + 1,
        'member_id': member_id,
        'member_name': data['members'][member_id]['name'],
        'amount': amount,
        'timestamp': datetime.now().isoformat()
    }
    
    data['payouts'].append(payout_record)
    data['members'][member_id]['total_received'] += amount
    
    save_data(data)
    click.echo(click.style(f"✓ Payout of ${amount:.2f} recorded for {payout_record['member_name']}", fg='green'))

@cli.command()
def members():
    """List all members and their contribution statistics."""
    data = load_data()
    
    if not data['members']:
        click.echo("No members found.")
        return
    
    rows = []
    for member_id, member in data['members'].items():
        net_balance = member['total_contributed'] - member['total_received']
        rows.append([
            member_id,
            member['name'],
            member['email'],
            f"${member['total_contributed']:.2f}",
            f"${member['total_received']:.2f}",
            f"${net_balance:.2f}"
        ])
    
    headers = ['ID', 'Name', 'Email', 'Contributed', 'Received', 'Net Balance']
    click.echo("\n" + tabulate(rows, headers=headers, tablefmt='grid'))

@cli.command()
def pool():
    """Show current stokvel pool status."""
    data = load_data()
    
    total_contributions = sum(c['amount'] for c in data['contributions'])
    total_payouts = sum(p['amount'] for p in data['payouts'])
    available_pool = total_contributions - total_payouts
    
    click.echo("\n" + "=" * 40)
    click.echo("STOKVEL POOL STATUS")
    click.echo("=" * 40)
    click.echo(f"Total Contributions: ${total_contributions:.2f}")
    click.echo(f"Total Payouts:       ${total_payouts:.2f}")
    click.echo(f"Available Pool:      ${available_pool:.2f}")
    click.echo("=" * 40 + "\n")

@cli.command()
@click.option('--limit', default=10, help='Number of recent transactions')
def history(limit):
    """Show recent contribution and payout history."""
    data = load_data()
    
    # Combine contributions and payouts
    transactions = []
    
    for c in data['contributions']:
        transactions.append({
            'type': 'CONTRIBUTION',
            'timestamp': c['timestamp'],
            'member': c['member_name'],
            'amount': c['amount']
        })
    
    for p in data['payouts']:
        transactions.append({
            'type': 'PAYOUT',
            'timestamp': p['timestamp'],
            'member': p['member_name'],
            'amount': p['amount']
        })
    
    # Sort by timestamp descending
    transactions.sort(key=lambda x: x['timestamp'], reverse=True)
    transactions = transactions[:limit]
    
    if not transactions:
        click.echo("No transaction history found.")
        return
    
    rows = []
    for t in transactions:
        rows.append([
            t['timestamp'][:19],
            t['type'],
            t['member'],
            f"${t['amount']:.2f}"
        ])
    
    headers = ['Timestamp', 'Type', 'Member', 'Amount']
    click.echo("\n" + tabulate(rows, headers=headers, tablefmt='grid'))

@cli.command()
def calculate_rotation():
    """Calculate fair rotation order based on contributions."""
    data = load_data()
    
    if not data['members']:
        click.echo("No members found.")
        return
    
    # Calculate rotation priority based on contribution ratio
    member_scores = []
    
    for member_id, member in data['members'].items():
        contributed = member['total_contributed']
        received = member['total_received']
        
        # Score = amount contributed - amount received
        score = contributed - received
        
        member_scores.append({
            'id': member_id,
            'name': member['name'],
            'contributed': contributed,
            'received': received,
            'score': score
        })
    
    # Sort by score descending (highest priority first)
    member_scores.sort(key=lambda x: x['score'], reverse=True)
    
    rows = []
    for i, m in enumerate(member_scores, 1):
        rows.append([
            i,
            m['name'],
            f"${m['contributed']:.2f}",
            f"${m['received']:.2f}",
            f"${m['score']:.2f}"
        ])
    
    headers = ['Priority', 'Member', 'Contributed', 'Received', 'Net Score']
    click.echo("\n" + tabulate(rows, headers=headers, tablefmt='grid'))
    click.echo("\n✓ Members are ordered by payout priority\n")
# END_STUDENT_VARIATION

if __name__ == '__main__':
    cli()
