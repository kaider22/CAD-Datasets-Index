"""Core dataset registry loader, schema validator, query engine, and download planner."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Optional

VALID_CATEGORIES = frozenset(
    {
        "computer-use-cad",
        "parametric-cad",
        "multimodal-cad",
        "gui-video-cad",
        "general-cua",
    }
)

VALID_DOWNLOAD_METHODS = frozenset({"huggingface", "git", "manual"})

DEFAULT_REGISTRY_PATH = Path(__file__).resolve().parent / "data" / "registry.json"


@dataclass(frozen=True)
class DatasetEntry:
    """Structured metadata record for a CAD or Computer-Use dataset."""

    id: str
    name: str
    category: str
    organization: str
    venue: str
    year: int
    size_gb: float
    license: str
    modalities: list[str]
    formats: list[str]
    url: str
    hf_repo: Optional[str]
    git_repo: Optional[str]
    download_method: str
    summary: str

    def to_dict(self) -> dict:
        return asdict(self)


def load_registry(registry_path: Optional[Path] = None) -> list[DatasetEntry]:
    """Load all dataset entries from the bundled JSON catalog."""
    path = Path(registry_path) if registry_path else DEFAULT_REGISTRY_PATH
    raw_items = json.loads(path.read_text(encoding="utf-8"))
    return [DatasetEntry(**item) for item in raw_items]


def get_dataset(dataset_id: str, entries: Optional[Iterable[DatasetEntry]] = None) -> DatasetEntry:
    """Look up a dataset by exact ID (case-insensitive)."""
    catalog = list(entries) if entries is not None else load_registry()
    needle = dataset_id.strip().lower()
    for entry in catalog:
        if entry.id.lower() == needle:
            return entry
    available = ", ".join(sorted(e.id for e in catalog))
    raise KeyError(f"Unknown dataset '{dataset_id}'. Available IDs: {available}")


def filter_datasets(
    entries: Optional[Iterable[DatasetEntry]] = None,
    *,
    query: Optional[str] = None,
    category: Optional[str] = None,
    modality: Optional[str] = None,
    max_size_gb: Optional[float] = None,
    download_method: Optional[str] = None,
) -> list[DatasetEntry]:
    """Filter datasets by free-text query, category, modality, size ceiling, or download method."""
    results = list(entries) if entries is not None else load_registry()

    if category:
        cat = category.strip().lower()
        results = [e for e in results if e.category.lower() == cat]

    if modality:
        mod = modality.strip().lower()
        results = [
            e for e in results if any(mod in m.lower() for m in e.modalities)
        ]

    if max_size_gb is not None:
        results = [e for e in results if e.size_gb <= max_size_gb]

    if download_method:
        dm = download_method.strip().lower()
        results = [e for e in results if e.download_method.lower() == dm]

    if query:
        q = query.strip().lower()
        results = [
            e
            for e in results
            if q in e.id.lower()
            or q in e.name.lower()
            or q in e.organization.lower()
            or q in e.summary.lower()
            or any(q in fmt.lower() for fmt in e.formats)
            or any(q in mod.lower() for mod in e.modalities)
        ]

    return results


def validate_registry(
    entries: Optional[Iterable[DatasetEntry]] = None,
    *,
    check_urls: bool = False,
    timeout_sec: float = 8.0,
) -> list[str]:
    """Validate catalog schema integrity and optionally probe upstream URLs.

    Returns a list of human-readable validation error strings (empty if valid).
    """
    catalog = list(entries) if entries is not None else load_registry()
    errors: list[str] = []
    seen_ids: set[str] = set()

    if not catalog:
        errors.append("Registry is empty.")
        return errors

    for idx, entry in enumerate(catalog):
        prefix = f"[{idx}:{entry.id or 'MISSING_ID'}]"
        if not entry.id or not entry.id.strip():
            errors.append(f"{prefix} Missing dataset id.")
        elif entry.id in seen_ids:
            errors.append(f"{prefix} Duplicate dataset id '{entry.id}'.")
        else:
            seen_ids.add(entry.id)

        if entry.category not in VALID_CATEGORIES:
            errors.append(
                f"{prefix} Invalid category '{entry.category}'. Expected one of {sorted(VALID_CATEGORIES)}."
            )

        if entry.download_method not in VALID_DOWNLOAD_METHODS:
            errors.append(
                f"{prefix} Invalid download_method '{entry.download_method}'."
            )

        if entry.download_method == "huggingface" and not entry.hf_repo:
            errors.append(f"{prefix} download_method is 'huggingface' but hf_repo is empty.")

        if entry.download_method == "git" and not entry.git_repo:
            errors.append(f"{prefix} download_method is 'git' but git_repo is empty.")

        if entry.size_gb <= 0:
            errors.append(f"{prefix} size_gb must be positive (got {entry.size_gb}).")

        if not (1990 <= entry.year <= 2035):
            errors.append(f"{prefix} year {entry.year} is out of valid range.")

        if not entry.license.strip():
            errors.append(f"{prefix} license must not be empty.")

        if not entry.modalities:
            errors.append(f"{prefix} modalities list must not be empty.")

        if not entry.formats:
            errors.append(f"{prefix} formats list must not be empty.")

        if not entry.url.startswith(("https://", "http://")):
            errors.append(f"{prefix} url '{entry.url}' must start with http:// or https://.")
        elif check_urls:
            req = urllib.request.Request(
                entry.url,
                method="HEAD",
                headers={"User-Agent": "cad-datasets-index-validator/1.0"},
            )
            try:
                with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                    if resp.status >= 400:
                        errors.append(f"{prefix} URL returned HTTP {resp.status}: {entry.url}")
            except urllib.error.HTTPError as exc:
                # Some servers reject HEAD with 403/405 even when live
                if exc.code not in (401, 403, 405, 429):
                    errors.append(f"{prefix} URL probe failed with HTTP {exc.code}: {entry.url}")
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{prefix} URL probe error for {entry.url}: {exc}")

    return errors


def build_download_command(entry: DatasetEntry, target_dir: Path) -> Optional[list[str]]:
    """Build the shell-safe command vector to fetch a dataset, or None if manual download is required."""
    dest = Path(target_dir).expanduser().resolve() / entry.id
    if entry.download_method == "huggingface" and entry.hf_repo:
        return [
            "huggingface-cli",
            "download",
            entry.hf_repo,
            "--repo-type",
            "dataset",
            "--local-dir",
            str(dest),
        ]
    if entry.download_method == "git" and entry.git_repo:
        return [
            "git",
            "clone",
            "--depth",
            "1",
            entry.git_repo,
            str(dest),
        ]
    return None
