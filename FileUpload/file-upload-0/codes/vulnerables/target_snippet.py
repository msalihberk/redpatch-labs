from pathlib import Path


def save_upload(upload_dir: Path, filename: str, content: bytes) -> str:
    """
    VULNERABLE IMPLEMENTATION:
    Writes the original filename directly into the public upload directory.
    """
    destination = upload_dir / filename
    destination.write_bytes(content)
    return filename
