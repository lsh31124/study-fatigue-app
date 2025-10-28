"""
Version information for Study Fatigue Log App
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"
__license__ = "MIT"
__description__ = "Study fatigue logging and analytics application"
__url__ = "https://github.com/username/study-fatigue-log"

# Version history
VERSION_INFO = {
    "major": 1,
    "minor": 0,
    "patch": 0,
    "release": "stable"
}


def get_version():
    """Return the current version string."""
    return __version__


def get_version_info():
    """Return detailed version information."""
    return VERSION_INFO
