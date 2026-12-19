#!/usr/bin/env python3
"""Module providing a helper function to compute pagination index ranges."""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return a tuple with the start and end indexes for a given page.

    Pages are 1-indexed, so page 1 starts at index 0. The end index is
    exclusive, matching Python slice semantics.
    """
    start: int = (page - 1) * page_size
    end: int = start + page_size
    return (start, end)
