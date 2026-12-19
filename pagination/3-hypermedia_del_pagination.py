#!/usr/bin/env python3
"""Module providing deletion-resilient hypermedia pagination."""

import csv
import math
from typing import Dict, List, Optional


class Server:
    """Server class to paginate a database of popular baby names.
    """
    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with empty dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Cached dataset
        """
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Dataset indexed by sorting position, starting at 0
        """
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            truncated_dataset = dataset[:1000]
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: Optional[int] = None,
                        page_size: int = 10) -> Dict:
        """Return a page of data starting at index, skipping deleted rows.

        The result holds the start index, the next index to query with, the
        page size and the page data, so no rows are missed if some were
        removed from the dataset between two queries.
        """
        if index is None:
            index = 0
        assert isinstance(index, int) and isinstance(page_size, int)
        assert page_size > 0
        assert 0 <= index < len(self.dataset())

        indexed = self.indexed_dataset()
        last_index = len(self.dataset())
        data: List[List] = []
        current = index
        while len(data) < page_size and current < last_index:
            if current in indexed:
                data.append(indexed[current])
            current += 1

        return {
            'index': index,
            'data': data,
            'page_size': page_size,
            'next_index': current,
        }
