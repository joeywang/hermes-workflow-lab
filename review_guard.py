"""Offline snapshot comparison, not a merge or approval decision."""

import re


def compare(review_base, review_head, current_base, current_head):
    """Compare full SHA-1 IDs supplied for the same pull request."""
    pins = (review_base, review_head, current_base, current_head)
    for pin in pins:
        if not isinstance(pin, str) or not re.fullmatch(r'[0-9a-fA-F]{40}', pin):
            return 'unknown'
        if pin == '0' * 40:
            return 'unknown'
    normalized = tuple(pin.lower() for pin in pins)
    return 'match' if normalized[:2] == normalized[2:] else 'stale'
