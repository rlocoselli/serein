"""Canonical store copy generator for the current release."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).resolve().parents[2] / 'scripts/refresh_store_release.py'),run_name='__main__')
