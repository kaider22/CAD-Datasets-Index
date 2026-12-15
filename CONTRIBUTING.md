# Contributing to CAD-Datasets-Index

Contributions adding new open-source Computer-Use CAD benchmarks, parametric solid-modeling corpora, or format loaders are welcome!

## Adding or Updating a Dataset

1. Add the structured metadata entry to `src/cad_datasets/data/registry.json`.
2. Ensure `datasets.csv` stays synchronized with `registry.json`.
3. Run schema validation and unit tests locally:

```bash
pip install -e .
cad-datasets validate --check-urls
python -m unittest discover -s tests -v
```

4. Open a Pull Request describing the dataset license, storage footprint, and primary evaluation or training use case.

## Inclusion Criteria

- Publicly accessible research or open-source dataset (HuggingFace, GitHub, or permanent academic archive).
- Clear licensing terms and reproducible download or request instructions.
- Direct relevance to Computer-Use GUI agents, parametric CAD generation, B-Rep geometric learning, or CAD UI video understanding.
