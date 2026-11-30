"""Email address validation using a regular expression."""

import re

# Pragmatic subset of RFC 5322: dot-separated atoms in the local part,
# and a domain of dot-separated labels ending in an alphabetic TLD.
_EMAIL_RE = re.compile(
    r"^(?!\.)(?!.*\.\.)[A-Za-z0-9!#$%&'*+/=?^_`{|}~.-]+(?<!\.)"
    r"@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,63}$"
)


def is_valid_email(email: str) -> bool:
    """Return True if ``email`` looks like a valid address, else False.

    Checks syntax only; it does not verify that the mailbox exists.
    """
    if not isinstance(email, str) or len(email) > 254:
        return False
    local, _, _ = email.partition("@")
    if len(local) > 64:
        return False
    return _EMAIL_RE.match(email) is not None
