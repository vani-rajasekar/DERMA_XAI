# DermaXAI

Reproducibility package for "DermaXAI", submitted to Scientific Reports.

## Repository layout

```
DermaXAI/
├── src/             — Python package (models, data, training)
├── configs/         — YAML configurations per dataset
├── notebooks/       — Jupyter notebooks (EDA, baselines, interpretation)
├── scripts/         — Reproduction shell scripts and figure regenerator
├── DATASETS.md      — Dataset DOIs, licences, download instructions
├── requirements.txt
├── environment.yml
└── LICENSE
```

## Requirements

```
python >= 3.10
torch >= 2.2
scikit-learn >= 1.4
pandas, numpy, matplotlib, seaborn
pyyaml, tqdm
```

## Reproducing results

```bash
python -m src.utils.seed --seed 42
bash scripts/run_all_experiments.sh
python scripts/make_figures.py
```

## License

Released under the MIT License.
