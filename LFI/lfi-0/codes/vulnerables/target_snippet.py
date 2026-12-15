from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
PUBLIC_DIR = BASE_DIR / "public"


def read_document(filename: str) -> str:
    """
    VULNERABLE IMPLEMENTATION:
    Traversal components are allowed when the requested path is resolved.
    """
    requested_path = PUBLIC_DIR / filename
    return requested_path.read_text(encoding="utf-8")
