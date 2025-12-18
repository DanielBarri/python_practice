# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a Python practice repository for implementing beginner-level projects. The goal is to work through the project ideas listed in `project_ideas.md` to build Python programming skills.

## Repository Structure

```
python/
├── number_guessing_game.py      # Completed: Basic loops and conditionals
├── simple_calculator.py         # Completed: Class-based structure
├── to_do.py                     # Completed: Lists, enumerate(), functions
├── projects-py/                 # Folder for projects requiring dependencies
│   ├── venv/                    # Virtual environment (gitignored)
│   ├── .env                     # Environment variables for API keys (gitignored)
│   ├── .gitignore               # Git ignore rules
│   ├── weather_app.py           # Completed: API usage, environment variables
│   ├── web_scraper.py           # Completed: BeautifulSoup, HTML parsing
│   ├── web_scraper_pagination.py # Completed: Multi-page scraping
│   └── pokemon_cli.py           # Bonus: Complex JSON, nested data structures
└── project_ideas.md             # Reference list of projects
```

## Running Programs

**Basic projects (root directory):**
```bash
python number_guessing_game.py
python simple_calculator.py
python to_do.py
```

**Projects with dependencies (projects-py directory):**
```bash
cd projects-py
source bin/activate  # Activate virtual environment
python weather_app.py
python web_scraper.py
python pokemon_cli.py
```

## Project Ideas Reference

The `project_ideas.md` file contains a curated list of 10 beginner Python projects:
1. ✓ Number Guessing Game (completed)
2. ✓ Simple Calculator (completed)
3. ✓ To-Do List Application (completed)
4. ✓ Weather App (completed)
5. ✓ Web Scraper (completed + pagination variant)
6. Password Generator
7. Hangman Game
8. Contact Book
9. File Organizer
10. Markdown to HTML Converter

**Bonus projects completed:**
- Pokemon CLI (PokeAPI integration)

## Virtual Environment Setup

Projects requiring external dependencies are in the `projects-py/` directory with a dedicated virtual environment:

```bash
cd projects-py
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
pip install requests beautifulsoup4 lxml python-dotenv
```

**Installed dependencies:**
- `requests` - HTTP library for API calls
- `beautifulsoup4` - HTML parsing for web scraping
- `lxml` - Fast XML/HTML parser
- `python-dotenv` - Load environment variables from .env files

## Environment Variables Pattern

For projects requiring API keys (weather_app.py), use `.env` files:

**Create `.env` file:**
```
WEATHER_API_KEY=your_api_key_here
```

**Load in code:**
```python
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('WEATHER_API_KEY')
```

Never commit `.env` files - they're in `.gitignore`.

## Code Style for New Projects

- Create self-contained, interactive CLI programs
- Use `input()` for user interaction and `print()` for output
- Structure can be either functional (like number_guessing_game.py) or class-based (like simple_calculator.py)
- Place main execution logic at the bottom of the file
- Use Pythonic patterns: `enumerate()` for iteration, `with open()` for files, specific exceptions (ValueError) over bare `except:`
- Use Python standard library when possible; add external dependencies only when required

## Key Patterns Established

**Error handling:**
- Check API response status codes before parsing
- Use specific exception types (ValueError, requests.exceptions.RequestException)
- Provide helpful error messages to users

**Working with APIs:**
- Explore API response structure first (make test requests)
- Understand nested JSON before writing extraction code
- Handle 404s and network errors gracefully

**Web scraping:**
- Use BeautifulSoup for HTML parsing
- Find elements with `find()` and `find_all()`
- Extract text with `.text` attribute
- Handle pagination by checking for empty results

**User experience:**
- Menu-driven interfaces with while loops
- Clear prompts and formatted output
- Option to quit/exit programs gracefully

## Implementation Notes

- Each project should be complete and fully functional
- Focus on the concepts mentioned in project_ideas.md for each project
- Manual testing via running the programs is expected
- API keys should be stored in `.env` files, never committed to git
