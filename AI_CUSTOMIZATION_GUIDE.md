# AI Customization Guide for Exam Templates

## Overview

This repository contains exam templates with special **variation blocks** that can be customized by AI assistants like Windsurf's Cascade. This guide explains how to use AI to personalize these templates for your specific exam scenario.

## What Are Variation Blocks?

Variation blocks are specially marked sections of code and documentation that are designed to be safely modified by AI. They're marked with comments like:

**Python:**
```python
# START_STUDENT_VARIATION
... customizable code ...
# END_STUDENT_VARIATION
```

**Markdown:**
```markdown
<!-- START_STUDENT_VARIATION -->
... customizable documentation ...
<!-- END_STUDENT_VARIATION -->
```

**Mermaid Diagrams:**
```
%% START_STUDENT_VARIATION
... customizable diagram ...
%% END_STUDENT_VARIATION
```

## How to Customize Templates Using Windsurf AI

### Step 1: Open This Repository in Windsurf

1. Open Windsurf IDE
2. Open this folder (`template_root/`)
3. Make sure you have AI Cascade credits available

### Step 2: Start a Customization Chat

Open the Cascade chat panel and use the following prompt:

---

## 🤖 PROMPT TO COPY AND PASTE:

```
I want to customize these exam templates for my specific scenario. Please help me personalize the templates by:

1. First, ASK ME questions about my desired customization:
   - What scenario/domain should the templates use? (e.g., e-commerce, healthcare, finance, social media)
   - What naming conventions do I prefer? (e.g., camelCase, snake_case)
   - What complexity level? (beginner-friendly, intermediate, advanced)
   - Any specific technologies or patterns I want to emphasize?
   - Which templates do I want to customize? (Q1, Q2, Q3, Q4, or all)

2. After understanding my preferences, customize ONLY the code/text inside variation blocks marked with:
   - Python: # START_STUDENT_VARIATION ... # END_STUDENT_VARIATION
   - Markdown: <!-- START_STUDENT_VARIATION --> ... <!-- END_STUDENT_VARIATION -->
   - Mermaid: %% START_STUDENT_VARIATION ... %% END_STUDENT_VARIATION

3. Rules you MUST follow:
   ✅ DO modify variable names, function names, class names
   ✅ DO change scenarios, examples, and use cases
   ✅ DO update documentation to match the new scenario
   ✅ DO keep code functional and runnable
   ✅ DO maintain the same structure and file organization
   ❌ DON'T modify code outside variation blocks
   ❌ DON'T change file names or folder structure
   ❌ DON'T break imports or dependencies
   ❌ DON'T remove essential functionality
   ❌ DON'T change the exam question format

4. For each template, show me:
   - What you're changing and why
   - A preview of the customization
   - Ask for my approval before proceeding

5. After customization, verify that:
   - All imports still work
   - Code is syntactically correct
   - Instructions are updated to match changes
   - Examples reflect the new scenario

Let's start! Please ask me questions about my preferences.
```

---

### Step 3: Answer the AI's Questions

The AI will ask you questions to understand your preferences. Be specific! Examples:

**Q: What scenario should we use?**
- "An online bookstore system"
- "A fitness tracking app"
- "A restaurant management system"
- "A student grade management system"

**Q: What naming conventions?**
- "Use snake_case for Python"
- "Use camelCase for JavaScript"
- "Use descriptive business names"

**Q: What complexity level?**
- "Beginner-friendly with lots of comments"
- "Intermediate with some advanced features"
- "Advanced with design patterns"

**Q: Which templates to customize?**
- "All templates (Q1-Q4)"
- "Just Q2 and Q3"
- "Only the Python CLI template"

### Step 4: Review and Approve Changes

The AI will show you proposed changes before making them. Review carefully:

- ✅ Check that the scenario makes sense
- ✅ Verify that code changes are logical
- ✅ Ensure documentation matches the code
- ✅ Confirm examples are relevant

If something doesn't look right, ask the AI to revise!

### Step 5: Test the Customized Templates

After customization, test each template:

```bash
# Test Q1 (System Design)
# No code to run, just review the diagram and answer

# Test Q2 (Python CLI)
cd q2_python_cli
pip install -r requirements.txt
python setup_db.py
python generate_data.py
python cli/main.py --help

# Test Q3 (FastAPI)
cd q3_fast_api
pip install -r requirements.txt
python main.py
# Visit http://localhost:8000/docs

# Test Q4 (Algorithm CLI)
cd q4_algo_cli
pip install -r requirements.txt
python cli/main.py --help
```

## Example Customization Scenarios

### Scenario 1: E-Commerce Platform

**Q1**: Design a distributed e-commerce system  
**Q2**: CLI for managing product inventory and orders  
**Q3**: API for tracking customer purchases and recommendations  
**Q4**: CLI for calculating shipping costs and delivery optimization  

### Scenario 2: Healthcare System

**Q1**: Design a telemedicine platform  
**Q2**: CLI for managing patient appointments and records  
**Q3**: API for tracking medical expenses and insurance claims  
**Q4**: CLI for scheduling doctors and patient triage  

### Scenario 3: Social Media App

**Q1**: Design a social media feed system  
**Q2**: CLI for managing user posts and interactions  
**Q3**: API for tracking user activity and analytics  
**Q4**: CLI for content moderation and ranking algorithms  

### Scenario 4: Financial System

**Q1**: Design a banking transaction system  
**Q2**: CLI for managing accounts and transfers  
**Q3**: API for tracking transactions and budgets  
**Q4**: CLI for calculating interest and loan payments  

## Template-Specific Customization Tips

### Q1 - System Design (Mermaid Diagram)

**What can be customized:**
- System components (services, databases, caches)
- Component names and purposes
- Data flows and interactions
- Technology choices

**Example changes:**
- "User Service" → "Patient Service"
- "Product Database" → "Medical Records DB"
- "Payment Gateway" → "Insurance Gateway"

### Q2 - Python CLI (Trading/Arbitrage Bot)

**What can be customized:**
- Domain (currently crypto trading)
- Asset types (stocks, commodities, NFTs)
- Trading strategy logic
- Venue names
- Database schema
- CLI command names

**Example changes:**
- ETH/BTC → AAPL/GOOGL (stock trading)
- VenueA/VenueB → NYSE/NASDAQ
- Arbitrage → Market making or portfolio optimization

### Q3 - FastAPI (Expense Tracker)

**What can be customized:**
- Domain (currently expense tracking)
- Data models (transactions, budgets)
- Categories (food, transport → any categories)
- Endpoint names
- Business logic

**Example changes:**
- Expense tracker → Order management system
- Categories → Order statuses
- Track expense → Create order
- expense_item → product_name

### Q4 - Algorithm CLI (Stokvel)

**What can be customized:**
- Problem domain (currently stokvel/savings club)
- Algorithm type (sorting, optimization, graph, etc.)
- Input/output formats
- Complexity requirements

**Example changes:**
- Stokvel → Task scheduling algorithm
- Member contributions → Resource allocation
- Payout calculation → Cost optimization

## Safety Guidelines

When customizing, ensure:

1. **Functionality**: Code must still run without errors
2. **Completeness**: All required features still present
3. **Testing**: Examples and test data must work
4. **Documentation**: Instructions match the customized code
5. **Dependencies**: All imports and requirements still valid
6. **Structure**: File organization unchanged
7. **Exam Format**: Questions still testable and gradeable

## Troubleshooting AI Customization

### Issue: AI changed code outside variation blocks
**Solution**: Ask AI to revert and only modify within variation blocks

### Issue: Customization broke imports
**Solution**: Ask AI to verify all imports and fix broken references

### Issue: Examples don't match new scenario
**Solution**: Ask AI to update all examples, test data, and documentation

### Issue: Code doesn't run after customization
**Solution**: Ask AI to:
1. Review error messages
2. Check syntax
3. Verify dependencies
4. Test the code

### Issue: Too many changes at once
**Solution**: Ask AI to customize one template at a time, starting with the simplest

## Advanced Customization

### Multi-Language Support

Ask AI to:
- Add comments in another language
- Translate documentation
- Keep code in English (standard practice)

### Adding Features

You can ask AI to add features within variation blocks:
- More CLI commands
- Additional API endpoints
- Extra validation rules
- New database fields

**Important**: Only add features that fit the exam scope!

### Changing Difficulty

**Make it easier:**
- Add more comments
- Simplify logic
- Provide more examples
- Add hints in documentation

**Make it harder:**
- Add edge cases
- Require more complex algorithms
- Remove some helper functions
- Add performance requirements

## Best Practices

1. **Start Small**: Customize one template first, test it, then move on
2. **Be Specific**: Give AI clear, detailed preferences
3. **Review Carefully**: Don't auto-approve all changes
4. **Test Thoroughly**: Run all code after customization
5. **Iterate**: If first attempt isn't perfect, ask AI to refine
6. **Document Changes**: Keep notes on what was customized
7. **Backup**: Keep original templates unchanged (copy before customizing)

## Example Conversation Flow

```
👤 User: "I want to customize for a library management system"

🤖 AI: "Great! Let me ask some questions:
      1. What specific aspects? (books, members, lending?)
      2. Should Q2 manage book inventory or member accounts?
      3. What should Q3 API track? (checkouts, fines, reservations?)
      4. Any specific requirements for Q4 algorithm?"

👤 User: "Q2 should manage book lending and returns,
       Q3 should track member checkouts and fines,
       Q4 should calculate overdue fines"

🤖 AI: "Perfect! Here's my plan:
      Q2: CLI commands for checkout, return, search books
      Q3: API endpoints for tracking loans and calculating fines
      Q4: Algorithm for fine calculation with grace periods
      
      Should I proceed?"

👤 User: "Yes, start with Q2"

🤖 AI: [Shows specific code changes]
      "Here's what I'll change in q2_python_cli/cli/trading.py:
      - Rename functions: execute_arbitrage_trade → checkout_book
      - Change database schema: trades → checkouts
      - Update CLI commands: execute → checkout
      
      Approve?"

👤 User: "Looks good, proceed!"

🤖 AI: [Makes changes and confirms]
      "✓ Q2 customized. Ready to test!
      Next, should I customize Q3?"
```

## FAQ

**Q: Can I customize after the exam has been customized?**  
A: Yes! You can ask AI to make additional changes anytime.

**Q: Can I undo customization?**  
A: Yes, either use git to revert or ask AI to restore original template.

**Q: How long does customization take?**  
A: Usually 5-10 minutes per template, depending on complexity.

**Q: Can AI add completely new files?**  
A: Only if they're within the template structure (e.g., new test files).

**Q: What if I want multiple different customizations?**  
A: Copy the template_root folder and customize each copy differently.

**Q: Can I mix customizations? (e.g., Q2 for finance, Q3 for e-commerce)**  
A: Yes! Each template can have a different scenario.

## Getting Help

If you encounter issues:

1. **Check this guide** for troubleshooting tips
2. **Ask AI to explain** what it changed and why
3. **Test incrementally** - verify each change works
4. **Use git** to track changes and revert if needed
5. **Start over** if customization goes wrong (keep backups!)

## Next Steps

After customization:

1. ✅ Test all templates thoroughly
2. ✅ Review the customized instructions.md files
3. ✅ Verify the scenario makes sense for an exam
4. ✅ Check that variation blocks are properly customized
5. ✅ Ensure code is ready for students to use

**Ready to customize? Copy the prompt above and start chatting with Cascade!** 🚀
