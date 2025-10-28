# 🤝 Contributing to Study Fatigue Log

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)

## 📜 Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and encourage diverse perspectives
- Focus on constructive feedback
- Prioritize the community's best interests

## 🚀 Getting Started

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Then clone your fork

git clone https://github.com/YOUR_USERNAME/study-fatigue-log.git
cd study-fatigue-log
```

### 2. Set Up Development Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Create a Branch

```bash
# Update develop branch
git checkout develop
git pull origin develop

# Create feature branch
git checkout -b feature/your-feature-name
```

## 🔄 Development Workflow

### Branch Strategy (Git Flow)

- `main`: Production-ready code
- `develop`: Integration branch for features
- `feature/*`: New features
- `bugfix/*`: Bug fixes
- `hotfix/*`: Urgent production fixes
- `release/*`: Release preparation

### Example Workflow

```bash
# Start a new feature
git checkout develop
git checkout -b feature/add-export-pdf

# Make changes and commit
git add .
git commit -m "feat(export): Add PDF export functionality"

# Push to your fork
git push origin feature/add-export-pdf

# Create Pull Request on GitHub
```

## 💻 Coding Standards

### Python Style Guide

Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide:

```python
# Good
def calculate_average_fatigue(logs: list) -> float:
    """Calculate average fatigue from logs.
    
    Args:
        logs: List of study log dictionaries
        
    Returns:
        Average fatigue value
    """
    if not logs:
        return 0.0
    return sum(log['fatigue'] for log in logs) / len(logs)

# Bad
def calc_avg(l):
    return sum(x['fatigue'] for x in l)/len(l)
```

### Module Structure

```python
# 1. Standard library imports
import json
from datetime import datetime

# 2. Third-party imports
import streamlit as st
import pandas as pd

# 3. Local imports
from models import StudyLog
from utils import DataManager
```

### Docstrings

Use Google-style docstrings:

```python
def get_subject_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate statistics grouped by subject.
    
    Args:
        df: DataFrame containing study logs
        
    Returns:
        DataFrame with aggregated statistics per subject
        
    Raises:
        ValueError: If df is empty
    """
    pass
```

## 📝 Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code formatting (no logic change)
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Build process or auxiliary tool changes

### Examples

```bash
feat(analytics): Add weekly trend chart

- Implement weekly data aggregation
- Add Plotly line chart for weekly trends
- Include date range selector

Closes #42
```

```bash
fix(data): Prevent duplicate entries

Fixed race condition when rapidly adding records.
Added validation to check for existing entries.

Fixes #56
```

### Scope Examples

- `analytics`: Analytics page
- `dashboard`: Dashboard page
- `data`: Data management
- `ui`: UI components
- `export`: Export functionality
- `docs`: Documentation

## 🔍 Pull Request Process

### Before Submitting

1. **Update your branch**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout your-feature-branch
   git merge develop
   ```

2. **Test your changes**
   ```bash
   # Run the app and test manually
   streamlit run main.py
   ```

3. **Check code quality**
   - Remove debug code
   - Check for proper formatting
   - Ensure docstrings are present
   - Update CHANGELOG.md if needed

### Creating Pull Request

1. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create PR on GitHub**
   - Base: `develop`
   - Compare: `your-feature-branch`
   - Title: Clear, descriptive title
   - Description: Explain what and why

3. **PR Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Breaking change
   - [ ] Documentation update
   
   ## Testing
   How did you test this?
   
   ## Screenshots (if applicable)
   Add screenshots here
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-reviewed code
   - [ ] Commented code (if needed)
   - [ ] Updated documentation
   - [ ] No new warnings
   - [ ] Added tests (if applicable)
   ```

### Review Process

1. Maintainer reviews PR
2. Address feedback if requested
3. Update PR with requested changes
4. Once approved, PR will be merged

## 🐛 Reporting Bugs

### Bug Report Template

```markdown
**Describe the bug**
A clear description of the bug

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen

**Screenshots**
If applicable, add screenshots

**Environment:**
 - OS: [e.g. Windows 10]
 - Python version: [e.g. 3.10]
 - Browser: [e.g. Chrome 120]

**Additional context**
Any other relevant information
```

## 💡 Suggesting Features

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
Description of the problem

**Describe the solution you'd like**
Clear description of what you want

**Describe alternatives you've considered**
Other solutions you've thought about

**Additional context**
Any other relevant information
```

## 📚 Resources

- [Git Flow Guide](GIT_FLOW.md)
- [README](README.md)
- [Python PEP 8](https://www.python.org/dev/peps/pep-0008/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Conventional Commits](https://www.conventionalcommits.org/)

## ❓ Questions?

- Open an issue with the `question` label
- Check existing issues for answers
- Reach out to maintainers

## 🎉 Thank You!

Your contributions make this project better for everyone. Thank you for taking the time to contribute! 🙏
