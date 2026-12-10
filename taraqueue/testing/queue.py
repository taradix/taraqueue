"""Queue fixtures."""

import pytest
from yarl import URL

from taraqueue import Queue


@pytest.fixture
def memory_queue():
    """Memory queue fixture."""
    url = URL.build(scheme="memory")
    return Queue.from_url(url)
