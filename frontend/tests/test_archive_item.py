from datetime import datetime
from unittest.mock import patch

from lib.data.archive_item import ArchiveItem


def test_archive_item_default_modified_on_evaluated_at_instantiation():
    with patch("lib.data.archive_item.datetime") as mock_dt:
        mock_dt.utcnow.side_effect = [
            datetime(2026, 1, 1, 10, 0, 0),
            datetime(2026, 1, 1, 10, 5, 0),
        ]
        item1 = ArchiveItem("q", "1", 100, "body", "v", "c", "u1", "u2", "cv", True)
        item2 = ArchiveItem("q", "2", 101, "body", "v", "c", "u1", "u2", "cv", True)

    assert item1.modified_on == "2026-01-01 10:00:00"
    assert item2.modified_on == "2026-01-01 10:05:00"
