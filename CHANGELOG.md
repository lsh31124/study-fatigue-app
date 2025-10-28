# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project structure
- Multi-module architecture

## [1.0.0] - 2025-10-28

### Added
- **Dashboard Page**: Overview of study logs with key statistics
- **Add Record Page**: Form to create new study logs
- **History Page**: View and manage all study records
- **Analytics Page**: Statistical analysis and visualizations
- **Data Models**: StudyLog class for data structure
- **Utilities**: DataManager, Statistics, FileExporter, Session management
- **UI Components**: Reusable header and sidebar components
- **Export Feature**: CSV and JSON export functionality
- **Filter & Sort**: Filter logs by subject, fatigue level, and sort options
- **Charts**: Interactive charts using Plotly
  - Fatigue trend over time
  - Subject-wise analysis
  - Study time distribution
  - Correlation analysis

### Features
- 📊 Real-time statistics dashboard
- ➕ Easy-to-use record input form
- 🎨 Intuitive fatigue visualization with emojis
- 📈 Multiple chart types for analysis
- 💾 Data export in CSV/JSON formats
- 🔍 Advanced filtering and sorting
- 📱 Responsive design
- 🎯 Multi-module architecture for scalability

### Technical
- Python 3.8+ support
- Streamlit 1.28.0+
- Pandas for data processing
- Plotly for visualization
- Modular code structure
- Type hints and docstrings
- Object-oriented design

### Documentation
- Comprehensive README with setup instructions
- Quick start guide (QUICKSTART.md)
- Git Flow guide (GIT_FLOW.md)
- Virtual environment setup instructions
- FAQ section
- Troubleshooting guide

---

## Version History Format

### Added
- New features

### Changed
- Changes in existing functionality

### Deprecated
- Soon-to-be removed features

### Removed
- Removed features

### Fixed
- Bug fixes

### Security
- Security vulnerabilities fixed

---

[Unreleased]: https://github.com/username/study-fatigue-log/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/username/study-fatigue-log/releases/tag/v1.0.0
