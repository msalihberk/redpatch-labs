from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
PUBLIC_DIR = (BASE_DIR / "public").resolve()
ALLOWED_DOCUMENTS = {"welcome.txt", "security.txt"}


def read_document(filename: str) -> str:
    """SECURE IMPLEMENTATION: Allow only known public document names."""
    if filename not in ALLOWED_DOCUMENTS:
        raise ValueError("Document access denied.")

    requested_path = (PUBLIC_DIR / filename).resolve()
    if requested_path.parent != PUBLIC_DIR:
        raise ValueError("Document access denied.")

    return requested_path.read_text(encoding="utf-8")
