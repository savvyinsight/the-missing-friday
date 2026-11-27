"""One clock tick in Monrovia. Run with Python 3.9+.

The Missing Friday • IANA tzdb 2025b • Africa/Monrovia
https://github.com/eggert/tz/blob/2025b/africa#L437-L443
The embedded public-domain TZif makes this check independent of the host tzdb.
"""

import base64
import io
import zlib
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ZONE_DATA = (
    b"eNoLicpMM2IgCBihGARCCGthBmIWIOb5DwRRVcvmgOgF8TlzwJKnovIYmZj////6hIEBTLIAyUlg"
    b"DQwMHD6+IQy+QOwOxFxAwoALALyDIFY="
)


def test_transition():
    records = io.BytesIO(zlib.decompress(base64.b64decode(ZONE_DATA)))
    zone = ZoneInfo.from_file(records, key="Africa/Monrovia")
    instant = datetime.fromisoformat("1972-01-07T00:44:30+00:00")
    before = (instant - timedelta(seconds=1)).astimezone(zone)
    after = instant.astimezone(zone)
    assert before.isoformat() == "1972-01-06T23:59:59-00:44:30"
    assert after.isoformat() == "1972-01-07T00:44:30+00:00"


if __name__ == "__main__":
    test_transition()
    print("PASS  Africa/Monrovia  1972-01-06T23:59:59-00:44:30 -> 1972-01-07T00:44:30+00:00")
