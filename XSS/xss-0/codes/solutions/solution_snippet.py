from html import escape


def sanitize_comment(message: str) -> str:
    """SECURE IMPLEMENTATION: Encode untrusted text for HTML rendering."""
    return escape(message, quote=True)
