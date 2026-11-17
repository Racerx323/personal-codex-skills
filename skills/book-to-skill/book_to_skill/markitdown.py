"""Use the workstation's required document reader without parser fallbacks."""

from pathlib import Path
import os
import subprocess

from book_to_skill.exceptions import ExtractionError

MARKITDOWN = Path.home() / '.headroom/bin/headroom-markitdown'
MARKITDOWN_EXTENSIONS = {'.pdf', '.doc', '.docx', '.ppt', '.pptx', '.xls', '.xlsx'}


def extract_with_markitdown(path: Path) -> str:
    """Read one authorized local document with the managed shim, failing closed."""
    if not MARKITDOWN.is_file() or not os.access(MARKITDOWN, os.X_OK):
        raise ExtractionError(f'Required document reader is unavailable: {MARKITDOWN}')
    try:
        source = path.resolve(strict=True)
        result = subprocess.run(
            [str(MARKITDOWN), str(source)],
            cwd=source.parent,
            capture_output=True,
            text=True,
            encoding='utf-8',
            timeout=180,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ExtractionError(f'MarkItDown failed for {path.name}: {exc}') from exc
    if result.returncode:
        raise ExtractionError(
            f'MarkItDown failed for {source.name} (exit {result.returncode}): '
            f'{result.stderr.strip()}'
        )
    if not result.stdout.strip():
        raise ExtractionError(f'MarkItDown returned no text for {source.name}; review extraction/OCR.')
    return result.stdout
