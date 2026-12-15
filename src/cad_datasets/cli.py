"""Command-line interface for querying, validating, and downloading CAD & Computer-Use datasets."""

from __future__ import annotations

import argparse
import csv
import io
import json
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Sequence

from .registry import (
    VALID_CATEGORIES,
    DatasetEntry,
    build_download_command,
    filter_datasets,
    get_dataset,
    load_registry,
    validate_registry,
)


def _format_table(entries: Sequence[DatasetEntry]) -> str:
    if not entries:
        return "No matching datasets found."
    headers = ("ID", "CATEGORY", "SIZE (GB)", "YEAR", "METHOD", "LICENSE")
    rows = [
        (
            e.id,
            e.category,
            f"{e.size_gb:.1f}",
            str(e.year),
            e.download_method,
            e.license[:24],
        )
        for e in entries
    ]
    widths = [
        max(len(headers[i]), *(len(r[i]) for r in rows))
        for i in range(len(headers))
    ]
    fmt = "  ".join(f"{{:<{w}}}" for w in widths)
    lines = [fmt.format(*headers), fmt.format(*("-" * w for w in widths))]
    lines.extend(fmt.format(*r) for r in rows)
    total_gb = sum(e.size_gb for e in entries)
    lines.append(f"\nTotal: {len(entries)} datasets (~{total_gb:.1f} GB)")
    return "\n".join(lines)


def _format_csv(entries: Sequence[DatasetEntry]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["id", "name", "category", "organization", "year", "size_gb", "license", "download_method", "url"])
    for e in entries:
        writer.writerow([e.id, e.name, e.category, e.organization, e.year, e.size_gb, e.license, e.download_method, e.url])
    return buf.getvalue().rstrip("\r\n")


def _cmd_list(args: argparse.Namespace) -> int:
    entries = filter_datasets(
        category=args.category,
        modality=args.modality,
        max_size_gb=args.max_size_gb,
    )
    if args.format == "json":
        print(json.dumps([e.to_dict() for e in entries], indent=2, ensure_ascii=False))
    elif args.format == "csv":
        print(_format_csv(entries))
    else:
        print(_format_table(entries))
    return 0


def _cmd_search(args: argparse.Namespace) -> int:
    entries = filter_datasets(query=args.query, category=args.category, max_size_gb=args.max_size_gb)
    if args.format == "json":
        print(json.dumps([e.to_dict() for e in entries], indent=2, ensure_ascii=False))
    else:
        print(_format_table(entries))
    return 0


def _cmd_info(args: argparse.Namespace) -> int:
    try:
        entry = get_dataset(args.dataset_id)
    except KeyError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps(entry.to_dict(), indent=2, ensure_ascii=False))
        return 0

    cmd = build_download_command(entry, Path("~/Datasets/CAD"))
    print(f"Dataset:        {entry.name} ({entry.id})")
    print(f"Category:       {entry.category}")
    print(f"Organization:   {entry.organization} ({entry.venue} {entry.year})")
    print(f"Size:           ~{entry.size_gb:.1f} GB")
    print(f"License:        {entry.license}")
    print(f"Formats:        {', '.join(entry.formats)}")
    print(f"Modalities:     {', '.join(entry.modalities)}")
    print(f"Homepage:       {entry.url}")
    print(f"Summary:        {entry.summary}")
    if cmd:
        print(f"Fetch Command:  {shlex.join(cmd)}")
    else:
        print(f"Fetch Command:  Manual download via {entry.url}")
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    entries = load_registry()
    errors = validate_registry(entries, check_urls=args.check_urls)
    if errors:
        print(f"Registry validation FAILED with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"Registry OK: validated {len(entries)} datasets across {len(VALID_CATEGORIES)} categories.")
    return 0


def _cmd_download(args: argparse.Namespace) -> int:
    try:
        entry = get_dataset(args.dataset_id)
    except KeyError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    target_root = Path(args.target_dir).expanduser()
    cmd = build_download_command(entry, target_root)
    if cmd is None:
        print(
            f"Dataset '{entry.id}' requires manual download / academic access request.\n"
            f"Visit: {entry.url}"
        )
        return 0

    print(f"Command: {shlex.join(cmd)}")
    if args.dry_run:
        return 0

    binary = cmd[0]
    if shutil.which(binary) is None:
        hint = "pip install huggingface_hub" if binary == "huggingface-cli" else f"install {binary}"
        print(f"Error: '{binary}' is not installed on PATH ({hint}).", file=sys.stderr)
        return 2

    target_root.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(cmd, check=False)
    return completed.returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cad-datasets",
        description="Query, validate, and download Computer-Use & Parametric CAD benchmark datasets.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List registered datasets with optional filters.")
    p_list.add_argument("--category", choices=sorted(VALID_CATEGORIES), help="Filter by taxonomy category.")
    p_list.add_argument("--modality", help="Filter by modality substring (e.g., brep, video, sketch).")
    p_list.add_argument("--max-size-gb", type=float, help="Only include datasets up to this size in GB.")
    p_list.add_argument("--format", choices=["table", "json", "csv"], default="table")
    p_list.set_defaults(func=_cmd_list)

    p_search = sub.add_parser("search", help="Full-text search across dataset names, formats, and summaries.")
    p_search.add_argument("query", help="Search keyword (e.g., AutoCAD, STEP, FreeCAD, trajectory).")
    p_search.add_argument("--category", choices=sorted(VALID_CATEGORIES))
    p_search.add_argument("--max-size-gb", type=float)
    p_search.add_argument("--format", choices=["table", "json"], default="table")
    p_search.set_defaults(func=_cmd_search)

    p_info = sub.add_parser("info", help="Show detailed metadata and download command for one dataset.")
    p_info.add_argument("dataset_id", help="Dataset identifier (e.g., markov-cad-1000h, cad-gen-freecad).")
    p_info.add_argument("--format", choices=["text", "json"], default="text")
    p_info.set_defaults(func=_cmd_info)

    p_val = sub.add_parser("validate", help="Validate registry schema integrity.")
    p_val.add_argument("--check-urls", action="store_true", help="Probe upstream dataset URLs over HTTPS.")
    p_val.set_defaults(func=_cmd_validate)

    p_dl = sub.add_parser("download", help="Download a dataset via huggingface-cli or git.")
    p_dl.add_argument("dataset_id", help="Dataset identifier to fetch.")
    p_dl.add_argument("--target-dir", default="~/Datasets/CAD", help="Destination root directory.")
    p_dl.add_argument("--dry-run", action="store_true", help="Print the resolved fetch command without executing.")
    p_dl.set_defaults(func=_cmd_download)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
