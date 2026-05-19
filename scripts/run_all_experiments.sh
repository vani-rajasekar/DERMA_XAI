#!/usr/bin/env bash
set -e
for cfg in configs/*.yaml; do
  python -m src.training.train --config "$cfg"
done
python scripts/make_figures.py
