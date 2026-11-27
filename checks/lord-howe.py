"""One clock tick in Lord Howe Island. Run with Python 3.9+.

The Missing Friday • IANA tzdb 2025b • Australia/Lord_Howe
https://github.com/eggert/tz/blob/2025b/australasia#L207-L213
The embedded public-domain TZif makes this check independent of the host tzdb.
"""

import base64
import io
import zlib
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ZONE_DATA = (
    b"eNoLicpMM2IgCBihGARCCGuxAGJWIJb8DwTFYuV3QIIi/9IegGgxC4cfYPp5VwaIllCMrQDTx3PA"
    b"fClGezBfarkfmC/9UBHMl2k3APNlDzKD+XKVfQUgWn76KrB5CpEFYL5iw3GwvJJTzwcQrZz5GCyv"
    b"opQH5qt6HgXzVd/fBvPVNZeD+ern94L5mpydYL7m+vlgvtbLbDBfe8YesPk6lzrA5utWzAPz9TZl"
    b"gfn6EQ1gvsEkHzDfMNYHzDcq0gPzjW31wHyTIAEw31RWAMw3M/wE5pv9+QTmW0jzge2zuHMFzLdc"
    b"/ggsb7VnG5hvfesSWN5m6SWw+2x3bQHz7Vq3gPn2s6aB+Q6p08B8x+bNYP1OrhVgvnPyVDDfRW8q"
    b"2DxX53Iw343VBizvrhwJ5rt/n/yBkZkJCllIggwMU1VAZvQsYGBhYFi4g5GTgWHyCgZ+BoZZGxhF"
    b"fXxDGBxdg0MYtA0NjQ2ApAGYNGTgsgGz7XQNDayMDYAcQyDTUMfX0EDPUM9Ax9cERHEBAMPugZ0="
)


def test_transition():
    records = io.BytesIO(zlib.decompress(base64.b64decode(ZONE_DATA)))
    zone = ZoneInfo.from_file(records, key="Australia/Lord_Howe")
    instant = datetime.fromisoformat("2024-04-06T15:00:00+00:00")
    before = (instant - timedelta(seconds=1)).astimezone(zone)
    after = instant.astimezone(zone)
    assert before.isoformat() == "2024-04-07T01:59:59+11:00"
    assert after.isoformat() == "2024-04-07T01:30:00+10:30"


if __name__ == "__main__":
    test_transition()
    print("PASS  Australia/Lord_Howe  2024-04-07T01:59:59+11:00 -> 2024-04-07T01:30:00+10:30")
