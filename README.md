# CAD Datasets Index (`cad-datasets`)

[![CI](https://github.com/kaider22/CAD-Datasets-Index/actions/workflows/ci.yml/badge.svg)](https://github.com/kaider22/CAD-Datasets-Index/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)

**Curated benchmark registry, schema validator, and CLI fetcher for Computer-Use GUI Agents and Parametric 3D CAD datasets.**

> [中文文档 (Chinese Guide)](docs/README_ZH.md) · [Dataset CSV](datasets.csv) · [JSON Registry](src/cad_datasets/data/registry.json)

Training and evaluating multimodal **Computer-Use Agents (CUAs)** and **Parametric CAD Foundation Models** requires navigating fragmented datasets spanning desktop GUI video + keystroke traces (`DWG`, `SLDPRT`, `CATPart`), executable feature histories (`FeatureScript`, `FCStd`), and B-Rep solid geometry (`STEP`).

`CAD-Datasets-Index` provides a unified, machine-validated catalog and zero-dependency Python CLI (`cad-datasets`) to search, filter by modality or storage budget, validate metadata integrity, and fetch open-source CAD & GUI agent corpora reproducibly.

---

## Quickstart (Python CLI & SDK)

```bash
git clone https://github.com/kaider22/CAD-Datasets-Index.git
cd CAD-Datasets-Index
pip install -e .
```

### Command-Line Usage

```bash
# List all 14 registered Computer-Use & Parametric CAD datasets
cad-datasets list

# Filter datasets under 15 GB for rapid prototyping
cad-datasets list --max-size-gb 15

# Search by CAD format, software, or modality (e.g., AutoCAD, STEP, FreeCAD, trajectory)
cad-datasets search FreeCAD

# Inspect detailed metadata and resolved fetch command
cad-datasets info markov-cad-1000h

# Preview or run dataset download (supports huggingface-cli and git)
cad-datasets download cad-gen-freecad --target-dir ~/Datasets/CAD --dry-run

# Validate catalog schema integrity (and optionally probe live upstream URLs)
cad-datasets validate
```

### Python API

```python
from cad_datasets import filter_datasets, get_dataset, load_registry

# Find lightweight parametric or multimodal datasets supporting STEP geometry
step_corpora = filter_datasets(query="STEP", max_size_gb=50.0)
for ds in step_corpora:
    print(f"{ds.id}: {ds.size_gb} GB ({ds.venue} {ds.year}) -> {ds.url}")

# Inspect a specific benchmark
mcad = get_dataset("markov-cad-1000h")
print(mcad.modalities, mcad.formats)
```

---

## Dataset Taxonomy & Registry (v1.0.0)

### 1. Computer-Use CAD Agent Benchmarks (`computer-use-cad`)

| ID | Dataset | Scale & Formats | Venue / Source | Size | License |
|----|---------|-----------------|----------------|------|---------|
| `markov-cad-1000h` | **Markov CAD 1000 Hours** | 1,021.6h / 597 workflows across AutoCAD, SOLIDWORKS, SketchUp, CATIA, Revit, Siemens NX (30fps video + keystroke/mouse events + rubrics) | [HuggingFace](https://huggingface.co/datasets/markov-ai/cad-1000-hours) | 256.6 GB | Open Source |
| `autocad-bench` | **AutoCAD Bench** | 50 isolated execution-level AutoCAD tasks graded via automated output `.DWG` verification | [Markov Suite](https://huggingface.co/datasets/markov-ai/cad-1000-hours) | 4.5 GB | Open Source |

### 2. Parametric & Feature-History CAD Corpora (`parametric-cad`)

| ID | Dataset | Scale & Formats | Venue / Source | Size | License |
|----|---------|-----------------|----------------|------|---------|
| `cadfs` | **CADFS** | 450,000 real-world CAD models in executable `FeatureScript` across 15 modeling operations | [CVPR 2026](https://voyleg.github.io/cadfs/) | ~100 GB | Academic OSS |
| `cad-gen-freecad` | **cad-gen-freecad** | Native FreeCAD `.FCStd` files preserving editable feature trees (Pad, Pocket, Loft, Sweep, Pattern) for RL | [HuggingFace](https://huggingface.co/datasets/gnucleus-ai/cad-gen-freecad) | ~2.0 GB | Apache-2.0 |
| `whucad-3d` | **WHUCAD 3D Parametric** | 146,066 vector-encoded 3D parametric models with 4x broader feature diversity | [ICAE 2025](https://github.com/fazhihe/WHUCAD) | ~2.5 GB | Academic OSS |
| `whucad-hpsketch` | **WHUCAD HPSketch (2D)** | 151,984 geometric primitives & 377,623 constrained 2D profiles across 29 sketch operations | [CAD 2025](https://github.com/fazhihe/HPSketch) | ~1.2 GB | Academic OSS |
| `deepcad` | **DeepCAD** | 178,238 sketch-and-extrude parametric construction command sequences (`JSON` / `STEP`) | [ICCV 2021](https://github.com/ChrisWu1997/DeepCAD) | ~8.4 GB | MIT |
| `abc-dataset` | **ABC Dataset** | 1,000,000+ analytic B-Rep solid models (`STEP` / `OBJ`) for geometric deep learning | [CVPR 2019](https://deep-geometry.github.io/abc-dataset/) | ~350 GB | Academic |

### 3. Multimodal & Cross-Modal CAD (`multimodal-cad`)

| ID | Dataset | Scale & Formats | Venue / Source | Size | License |
|----|---------|-----------------|----------------|------|---------|
| `mm-cad` | **MM-CAD (A & B)** | 33,816 multi-view/sketch/point-cloud/text models + 192,626 annotated ABC B-Rep models | [SGP 2026](https://github.com/exanos/MMCAD) | ~50 GB | CC-BY-NC-4.0 |
| `seek-cad` | **Seek-CAD** | ~40,000 models (~70% advanced fillet/chamfer/shell/revolve ops) + 23,313 Text-SSR pairs | [ICLR 2026](https://github.com/Sunny-Hack/Seek-CAD) | ~5.0 GB | MIT |

### 4. CAD UI Interaction Video (`gui-video-cad`)

| ID | Dataset | Scale & Formats | Venue / Source | Size | License |
|----|---------|-----------------|----------------|------|---------|
| `videocad` | **VIDEOCAD** | 41,005 annotated Onshape browser CAD recordings pairing low-level UI clicks with high-level CAD ops | [NeurIPS 2026](https://arxiv.org/abs/2505.24838) | ~20 GB | Academic OSS |

### 5. General Desktop Computer-Use Agent Baselines (`general-cua`)

| ID | Dataset | Scale & Formats | Venue / Source | Size | License |
|----|---------|-----------------|----------------|------|---------|
| `computer-use-large` | **Markov Computer-Use Large** | 48,478 videos (~12,300h) across Blender, AutoCAD, Photoshop, Excel, Salesforce, VS Code | [HuggingFace](https://huggingface.co/datasets/markov-ai/computer-use-large) | 152 GB | CC-BY-4.0 |
| `agentnet` | **AgentNet / OpenCUA** | 22,625 desktop trajectories (Windows/macOS/Ubuntu, avg 18.6 steps) with reflective CoT | [NeurIPS 2025](https://huggingface.co/datasets/xlangai/AgentNet) | ~10 GB | MIT |
| `osworld` | **OSWorld / OSWorld-Verified** | 369 real-VM execution-graded desktop evaluation tasks across Ubuntu, Windows, and macOS | [NeurIPS 2024](https://github.com/xlang-ai/OSWorld) | ~1.5 GB | Apache-2.0 |

---

## Shell Batch Downloader

For headless GPU servers without installing the Python package, a standalone shell helper (`download.sh`) is also maintained:

```bash
# Fetch all lightweight repositories (<10 GB)
bash download.sh all-small

# Fetch specific HuggingFace dataset (requires huggingface_hub)
bash download.sh markov-cad-1000h
```

---

## Development & Testing

```bash
python -m pip install -e .
cad-datasets validate
python -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on submitting new CAD or Computer-Use datasets and [SECURITY.md](SECURITY.md) for safe handling of parametric CAD macros.

## Maintainer & License

Maintained by **Hui Luo** ([@kaider22](https://github.com/kaider22)).  
Released under the [MIT License](LICENSE). Third-party datasets indexed by this registry remain subject to their respective upstream licenses.
