"""The files vision may read: only below the allowed directories, only images and PDFs, not too large."""

import subprocess
import tempfile
from pathlib import Path

from mcp.server.mcpserver.exceptions import ToolError

IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".webp"}


def resolve_allowed(path: str, allowed_dirs: tuple[Path, ...], max_bytes: int) -> Path:
    if not allowed_dirs:
        raise ToolError("File access is off: LOCAL_LLM_ALLOWED_DIRS names no directory.")
    # resolve() follows symlinks and removes "..", so neither leads out of an allowed directory
    resolved = Path(path).expanduser().resolve()
    if not any(resolved.is_relative_to(d.expanduser().resolve()) for d in allowed_dirs):
        raise ToolError(f"{path} is not in an allowed directory ({', '.join(str(d) for d in allowed_dirs)}).")
    if resolved.suffix.lower() not in IMAGE_TYPES | {".pdf"}:
        raise ToolError(f"{path} is neither an image ({', '.join(sorted(IMAGE_TYPES))}) nor a PDF.")
    if not resolved.is_file():
        raise ToolError(f"{path} is not a file.")
    if resolved.stat().st_size > max_bytes:
        raise ToolError(f"{path} is too large (more than {max_bytes} bytes).")
    return resolved


def render_pdf(path: Path, first: int, last: int, dpi: int) -> list[bytes]:
    """The pages first..last of a PDF as PNG images, rendered by poppler's pdftoppm."""
    with tempfile.TemporaryDirectory() as out:
        result = subprocess.run(
            ["pdftoppm", "-png", "-r", str(dpi), "-f", str(first), "-l", str(last), str(path), f"{out}/page"],
            capture_output=True,
            text=True,
            timeout=300,
            check=False,
        )
        if result.returncode != 0:
            raise ToolError(f"pdftoppm could not render {path.name}: {result.stderr.strip()[:200]}")
        # page-01.png, page-02.png, ...: the same width for every page, so sorting by name keeps the order
        return [page.read_bytes() for page in sorted(Path(out).glob("page-*.png"))]
