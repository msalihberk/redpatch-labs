def sanitize_comment(message: str) -> str:
    """
    VULNERABLE IMPLEMENTATION:
    Returns user-controlled HTML unchanged so a stored script can execute.
    """
    return message
