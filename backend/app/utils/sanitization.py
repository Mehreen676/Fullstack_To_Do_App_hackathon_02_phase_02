"""
Input sanitization utilities to prevent XSS attacks.

Per FR-025: System MUST sanitize user input to prevent XSS attacks.
"""
import html
from typing import Optional


def sanitize_string(input_str: Optional[str]) -> Optional[str]:
    """
    Sanitize string input to prevent XSS attacks.

    Converts HTML special characters to HTML entities to prevent
    script injection and other XSS vectors.

    Per FR-025: All user-provided strings must be sanitized before storage.

    Args:
        input_str: Raw user input string

    Returns:
        Sanitized string with HTML entities escaped, or None if input is None

    Examples:
        >>> sanitize_string("<script>alert('XSS')</script>")
        "&lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;"

        >>> sanitize_string("Normal text")
        "Normal text"

        >>> sanitize_string(None)
        None
    """
    if input_str is None:
        return None

    # Escape HTML special characters
    # This converts: < > & " '
    # To: &lt; &gt; &amp; &quot; &#x27;
    sanitized = html.escape(input_str, quote=True)

    return sanitized


def sanitize_task_input(title: str, description: Optional[str] = None) -> tuple[str, Optional[str]]:
    """
    Sanitize task input fields (title and description).

    Per FR-025: Task creation and update must sanitize all user input.

    Args:
        title: Task title (required)
        description: Task description (optional)

    Returns:
        Tuple of (sanitized_title, sanitized_description)

    Raises:
        ValueError: If title is empty after sanitization
    """
    # Sanitize title
    sanitized_title = sanitize_string(title)

    if not sanitized_title or sanitized_title.strip() == "":
        raise ValueError("Title cannot be empty")

    # Sanitize description
    sanitized_description = sanitize_string(description) if description else None

    return (sanitized_title, sanitized_description)
