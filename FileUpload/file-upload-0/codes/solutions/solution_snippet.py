from pathlib import Path
from uuid import uuid4

ALLOWED_EXTENSIONS = {".jpg", ".png", ".pdf", ".txt"}


def save_upload(upload_dir: Path, filename: str, content: bytes) -> str:
    """SECURE IMPLEMENTATION: Allowlist extensions and generate a random name."""
    source_name = Path(filename)
    if source_name.suffix.lower() not in ALLOWED_EXTENSIONS:
        raise ValueError("File type is not allowed.")

    generated_name = f"{uuid4().hex}{source_name.suffix.lower()}"
    (upload_dir / generated_name).write_bytes(content)
    return generated_name
