"""Make the build/ modules importable from the tests."""
import os
import sys

BUILD = os.path.join(os.path.dirname(__file__), "..", "build")
sys.path.insert(0, os.path.abspath(BUILD))
