# Security Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 1.0.x   | Yes       |

## Scope & Safe Dataset Handling

`cad-datasets-index` constructs shell-safe subprocess command vectors (`huggingface-cli` and `git clone`) without invoking `shell=True` and never executes untrusted scripts bundled inside third-party CAD archives.

When working with downloaded CAD macros or parametric scripts (e.g., FreeCAD Python macros, FeatureScript, or AutoCAD LISP), always inspect or run evaluation harnesses inside isolated containers or virtual machines.

## Reporting a Vulnerability

Please report security issues (such as command injection risks, malicious upstream mirror hijacks, or path traversal bugs) via GitHub Security Advisories or directly to the maintainer (`luoh48142@gmail.com`).
