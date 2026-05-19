"""Regenerate all manuscript figures (calls ../figures/generate_figures.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "figures"))
# Per-paper figure generation is configured in ../figures/generate_figures.py
print("See ../figures/generate_figures.py for the regeneration recipe.")
