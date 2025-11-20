# Exam Template Repository

A comprehensive exam template system with AI-powered customization for students. This repository provides safe, functional, and extensible templates for multiple exam question types, designed to be customized using AI assistants like Windsurf's Cascade.

## Overview

This repository contains ready-to-use exam templates that can be personalized using AI:

1. **Templates** covering common exam question types (system design, CLI apps, APIs, algorithms)
2. **Variation blocks** marking code/content that can be safely customized
3. **AI customization** using Windsurf (or other AI assistants)
4. **Comprehensive documentation** for each template
5. **Working examples** with sample data generators

## Repository Structure

```
template_root/
├── q1_system_design/          # Question 1: System Architecture & Design
│   ├── diagram.mmd            # Mermaid diagram template
│   └── answer.md              # Theory answer template
│
├── q2_python_cli/             # Question 2: Database & Python CLI
│   ├── requirements.txt
│   ├── cli/
│   │   ├── main.py           # Click CLI application
│   │   └── trading.py        # Trading logic
│   ├── setup_db.py           # Database initialization
│   ├── generate_data.py      # Synthetic data generator
│   └── instructions.md       # Setup and usage guide
│
├── q3_fast_api/               # Question 3: FastAPI Expense Tracker
│   ├── requirements.txt
│   ├── main.py                # FastAPI application
│   ├── database.py            # SQLite setup
│   ├── models.py              # Pydantic models
│   ├── generate_data.py       # Sample data generator
│   └── instructions.md        # Setup and API documentation
│
├── q4_algo_cli/               # Question 4: Algorithm CLI
│   ├── requirements.txt
│   ├── cli/
│   │   └── main.py           # Stokvel management CLI
│   └── instructions.md       # Usage instructions
│
├── AI_CUSTOMIZATION_GUIDE.md  # Guide for using AI to customize templates
└── README.md                   # This file
```

## Quick Start

### Prerequisites

- Python 3.8+
- Windsurf IDE (recommended) or any code editor
- pip package manager

### Option 1: Use Templates As-Is (No Customization)

1. **Clone or download this repository**

2. **Navigate to a question folder**
   ```bash
   cd q2_python_cli  # or q3_fast_api, q4_algo_cli
   ```

3. **Follow the instructions.md** in that folder
   ```bash
   # Install dependencies
   pip install -r requirements.txt
   
   # Run the application (varies by question)
   python main.py
   ```

### Option 2: Customize Templates Using AI (Recommended)

**This is the cool part!** You can use Windsurf's built-in AI to customize these templates for any scenario.

1. **Open this repository in Windsurf IDE**

2. **Read the AI Customization Guide**
   - Open `AI_CUSTOMIZATION_GUIDE.md`
   - Copy the provided prompt

3. **Start a Cascade chat** and paste the prompt

4. **Answer the AI's questions** about your preferences:
   - What domain/scenario? (e-commerce, healthcare, finance, etc.)
   - What complexity level?
   - Which templates to customize?

5. **Review and approve** the AI's proposed changes

6. **Test your customized templates!**

**No API keys needed** - uses your Windsurf AI credits!

### What You Get

Each question folder contains:
- `instructions.md` - Complete setup and usage guide
- `requirements.txt` - Python dependencies
- Fully functional, runnable code
- Sample data generators
- Variation blocks for AI customization

## Template Features

### Question 1: System Design
- **Mermaid diagram** with variation blocks for architecture components
- **Markdown answer** template with customizable sections
- **Topics**: Three-tier architecture, caching, scalability trade-offs

### Question 2: Python CLI Trading System
- **Click-based** command-line interface
- **SQLite** database for transaction storage
- **Features**: Trade execution, portfolio tracking, transaction history
- **Logging**: File and console output
- **Variation blocks** in CLI commands and business logic

### Question 3: FastAPI Expense Tracker
- **FastAPI** with automatic documentation
- **Pydantic** models for validation
- **Features**: Track expenses, view with filters, duplicate prevention
- **SQLite** database with unique constraints
- **Synthetic data** generator
- **Variation blocks** in endpoints, models, and business logic

### Question 4: Algorithm CLI
- **Stokvel management** system (savings club)
- **JSON-based** data storage (no database)
- **Algorithm**: Fair rotation calculation based on contributions
- **Features**: Member management, contributions, payouts, statistics
- **Variation blocks** in core algorithm logic

## Variation Block System

All customizable content is wrapped in variation markers:

**Python files:**
```python
# START_STUDENT_VARIATION
# Customizable code here
# END_STUDENT_VARIATION
```

**Markdown files:**
```markdown
<!-- START_STUDENT_VARIATION -->
Customizable content here
<!-- END_STUDENT_VARIATION -->
```

**Mermaid diagrams:**
```mermaid
%% START_STUDENT_VARIATION
Customizable diagram here
%% END_STUDENT_VARIATION
```

### Safety Guarantees

- Only content **between markers** is modified
- All imports, dependencies, and structure remain stable
- Generated code is **syntactically valid** and runnable
- Changes are **meaningful** but maintain educational value
- No destructive modifications to core functionality

## Customization with AI

Using Windsurf's Cascade (or similar AI), you can customize templates for any scenario:

### Example Scenarios

**E-commerce/Retail:**
- Product catalogs, inventory management
- Order processing, shopping carts
- Customer tracking, recommendations

**Finance/Banking:**
- Account management, transactions
- Portfolio tracking, trading
- Budget management, expense tracking

**Healthcare/Medical:**
- Patient records, appointments
- Medical expenses, insurance claims
- Doctor scheduling, triage systems

**Education/Learning:**
- Student management, grades
- Course assignments, submissions
- Library systems, book lending

**Social Media/Community:**
- User posts, interactions
- Content moderation, ranking
- Activity tracking, analytics

### What AI Can Customize

✅ Variable and function names  
✅ Class and model names  
✅ Business logic and algorithms  
✅ Documentation and examples  
✅ Database schemas (fields, tables)  
✅ API endpoints and CLI commands  
✅ Sample data and test cases  

❌ File structure (stays the same)  
❌ Core imports and dependencies  
❌ Code outside variation blocks  
❌ Exam question format  

**See `AI_CUSTOMIZATION_GUIDE.md` for detailed instructions!**

## How AI Customization Works

The templates use a **variation block system**:

1. **AI identifies** code/content between START/END markers
2. **AI asks questions** to understand your preferences
3. **AI proposes changes** within variation blocks only
4. **You review and approve** each change
5. **AI applies changes** safely without breaking code

### Safety Features

✅ Only modifies content in variation blocks  
✅ Preserves all imports and dependencies  
✅ Maintains file structure  
✅ Keeps code runnable and functional  
✅ Updates documentation to match changes  
✅ You approve every change before it's applied  

### Why Use AI Customization?

- **Faster**: Customize in minutes instead of hours
- **Consistent**: AI maintains coherent changes across files
- **Educational**: Learn by seeing how code can be adapted
- **Flexible**: Easily try different scenarios
- **Interactive**: AI asks questions to understand your needs
- **Free**: Uses your Windsurf credits (no OpenAI API key needed)

## Best Practices

### For Students

1. **Run templates first** before making changes
2. **Read instructions.md** in each question folder
3. **Install dependencies** in isolated virtual environments
4. **Test thoroughly** after any modifications
5. **Keep variation markers** if you want to re-customize

### For Instructors

1. **Review base templates** before distributing
2. **Test AI customization** with various scenarios
3. **Provide Windsurf access** or alternative AI editor
4. **Validate student outputs** for functionality
5. **Update variation blocks** to match curriculum changes
6. **Share the AI_CUSTOMIZATION_GUIDE.md** with students

## Troubleshooting

### AI Customization Issues
- **AI changed wrong code**: Ask it to only modify variation blocks
- **Code doesn't run**: Ask AI to review and fix errors
- **Too many changes**: Customize one template at a time
- **Need to undo**: Use git revert or ask AI to restore original

### Template Not Running
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check Python version compatibility (3.8+)
- Review error messages in `trading.log` or console output

### Customization Best Practices
- Start with one template (try Q2 or Q3 first)
- Be specific about your scenario preferences
- Review each AI-proposed change carefully
- Test the code after customization
- Keep backups of original templates

### FastAPI Specific Issues (Q3)
- Database auto-created on first run
- Visit `/docs` for interactive API documentation
- Check port 8000 is not already in use

## Technical Details

### Dependencies

**Question 2 & 4:**
- `click==8.1.7` - CLI framework
- `tabulate==0.9.0` - Table formatting

**Question 3:**
- `fastapi==0.104.1` - Web framework
- `uvicorn==0.24.0` - ASGI server
- `pydantic==2.5.0` - Data validation

### Python Version
- Minimum: Python 3.8
- Recommended: Python 3.10+

### Database Support
- **Q1**: No database (diagram and theory)
- **Q2**: SQLite (file-based, auto-created)
- **Q3**: SQLite (file-based, auto-created)
- **Q4**: JSON file storage (no database)

## Security Considerations

⚠️ **Important Security Notes:**

1. **Credentials**: Never commit API keys or passwords to version control
2. **Production Use**: These are educational templates - add security for production
3. **Database**: Use proper authentication in production
4. **Input Validation**: All templates include basic validation
5. **CORS**: Configure properly for web deployment

## Extending the Templates

### Adding New Variation Blocks

1. Wrap new customizable content in appropriate markers
2. Test with the customization script
3. Ensure content remains functional when modified

### Adding New Questions

1. Create a new directory under `template_root/`
2. Add variation markers to customizable sections
3. Include `instructions.md` and `requirements.txt`
4. Update this README and AI_CUSTOMIZATION_GUIDE.md

### Improving AI Customization

- Add more variation blocks to existing templates
- Create example scenarios in AI_CUSTOMIZATION_GUIDE.md
- Provide more specific prompts for different use cases
- Test with different AI models (Claude, ChatGPT, etc.)

## Support

For issues or questions:
1. Check `instructions.md` in each question folder
2. Review `AI_CUSTOMIZATION_GUIDE.md` for customization help
3. Examine variation block syntax in code
4. Start with simple customizations first
5. Use Windsurf's Cascade chat for help