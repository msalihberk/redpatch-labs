import json
from typing import Any


def deserialize_object(raw_payload: bytes) -> dict[str, Any]:
    """SECURE IMPLEMENTATION: Parse only JSON and accept a strict object shape."""
    value = json.loads(raw_payload.decode("utf-8"))
    if not isinstance(value, dict):
        raise ValueError("Payload must be a JSON object.")

    allowed_keys = {"name", "count"}
    if set(value) - allowed_keys:
        raise ValueError("Payload contains unsupported fields.")
    if not isinstance(value.get("name"), str):
        raise ValueError("name must be a string.")
    if not isinstance(value.get("count"), int):
        raise ValueError("count must be an integer.")

    return value
