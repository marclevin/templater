# Question 4: Algorithm CLI - Stokvel Management

## Overview

This CLI application manages a stokvel (savings club) where members contribute money and receive payouts in rotation.

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python cli/main.py [command]
   ```

## Usage

<!-- START_STUDENT_VARIATION -->
### Add a Member
```bash
python cli/main.py add-member --name "John Doe" --email "john@example.com"
```

### Record a Contribution
```bash
python cli/main.py contribute --member-id 1 --amount 100.00
```

### Record a Payout
```bash
python cli/main.py payout --member-id 1 --amount 500.00
```

### List All Members
```bash
python cli/main.py members
```

### View Pool Status
```bash
python cli/main.py pool
```

### View Transaction History
```bash
python cli/main.py history --limit 20
```

### Calculate Rotation Priority
```bash
python cli/main.py calculate-rotation
```
<!-- END_STUDENT_VARIATION -->

## Features

- **Member Management**: Add and track stokvel members
- **Contribution Tracking**: Record member contributions
- **Payout Management**: Distribute funds to members with validation
- **Pool Monitoring**: View total pool status
- **Fair Rotation**: Algorithm calculates payout priority based on net contributions
- **Transaction History**: Review all contributions and payouts

## Algorithm Logic

The rotation calculation uses a simple fairness algorithm:
- **Score = Total Contributed - Total Received**
- Members with higher scores have higher priority for next payout
- This ensures members who contribute more but receive less get priority

## Data Storage

All data is stored in `stokvel_data.json` in the same directory as the CLI script.
