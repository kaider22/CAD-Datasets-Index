"""CAD Datasets Index: Registry, validator, and CLI for Computer-Use & Parametric CAD datasets."""

from .registry import (
    VALID_CATEGORIES,
    VALID_DOWNLOAD_METHODS,
    DatasetEntry,
    build_download_command,
    filter_datasets,
    get_dataset,
    load_registry,
    validate_registry,
)

__version__ = "1.0.0"
__all__ = [
    "__version__",
    "VALID_CATEGORIES",
    "VALID_DOWNLOAD_METHODS",
    "DatasetEntry",
    "build_download_command",
    "filter_datasets",
    "get_dataset",
    "load_registry",
    "validate_registry",
]
