# \# Secure Task Manager CLI

# 

# Python Backend Developer | Security-Focused

# 

# ---

# 

# Project Overview:

# 

# Secure Task Manager CLI is a Python command-line tool for managing tasks. 

# It is designed with clean architecture, secure coding practices, and logging. 

# This project demonstrates backend development with a security focus.

# 

# Features (Planned):

# 

# \- Add, remove, update tasks

# \- Mark tasks as complete

# \- Store tasks securely in JSON format

# \- Logging for audit purposes

# \- Input validation and error handling

# \- Easily extendable architecture

# 

# Architecture Overview:

# 

# secure-task-manager-cli/

# &nbsp; app/

# &nbsp;   main.py          # CLI entry point

# &nbsp;   task\_manager.py  # Business logic

# &nbsp;   storage.py       # JSON file handling

# &nbsp;   logger.py        # Logging configuration

# &nbsp;   exceptions.py    # Custom exceptions

# &nbsp; tests/             # Unit tests

# &nbsp; data/              # tasks.json storage

# &nbsp; venv/              # Virtual environment (ignored in Git)

# &nbsp; requirements.txt

# &nbsp; README.md

# &nbsp; .gitignore

# 

# Installation:

# 

# 1\. Clone the repository:

# &nbsp;  git clone https://github.com/hectorrodriguezlara/secure-task-manager-cli.git

# &nbsp;  cd secure-task-manager-cli

# 

# 2\. Create a virtual environment:

# &nbsp;  python -m venv venv

# 

# 3\. Activate virtual environment:

# &nbsp;  PowerShell: .\\venv\\Scripts\\Activate.ps1

# &nbsp;  Git Bash: source venv/Scripts/activate

# 

# 4\. Install dependencies:

# &nbsp;  pip install -r requirements.txt

# 

# Usage:

# 

# Run the CLI:

# &nbsp;  python app/main.py

# 

# You should see:

# &nbsp;  Secure Task Manager CLI is running...

# 

# Security Considerations:

# 

# \- Input validation prevents invalid or malicious entries

# \- Logging allows auditing actions

# \- Future improvements will include hashed task storage

# 

# Future Improvements:

# 

# \- CLI commands for filtering and searching tasks

# \- Encrypted JSON storage

# \- Integration with database backend

# \- Unit tests for all modules

# 

# Author:

# 

# Hector Rodriguez Lara – https://github.com/hectorrodriguezlara/



