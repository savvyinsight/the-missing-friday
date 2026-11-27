"""One clock tick in Kwajalein. Run with Python 3.9+.

The Missing Friday • IANA tzdb 2025b • Pacific/Kwajalein
https://github.com/eggert/tz/blob/2025b/australasia#L498-L506
The embedded public-domain TZif makes this check independent of the host tzdb.
"""

import base64
import io
import zlib
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ZONE_DATA = (
    b"eNoLicpMM2IgCBihGARCCGthg2KJ/0BQZyahAKIPvjW9AKJPvuJKANHn3Ro/gOj/bdIBIE06ZXwO"
    b"jEzMjCysDAxzHoBEZm1gYGFg6FnAwMHAUDeBgef//3AHBgEGhhUHGER8fEMYtA0NgdiAQdvAkkHX"
    b"0AjINmLgsgGSdkAeFwB5FjFA"
)


def test_transition():
    records = io.BytesIO(zlib.decompress(base64.b64decode(ZONE_DATA)))
    zone = ZoneInfo.from_file(records, key="Pacific/Kwajalein")
    instant = datetime.fromisoformat("1969-09-30T13:00:00+00:00")
    before = (instant - timedelta(seconds=1)).astimezone(zone)
    after = instant.astimezone(zone)
    assert before.isoformat() == "1969-09-30T23:59:59+11:00"
    assert after.isoformat() == "1969-09-30T01:00:00-12:00"


if __name__ == "__main__":
    test_transition()
    print("PASS  Pacific/Kwajalein  1969-09-30T23:59:59+11:00 -> 1969-09-30T01:00:00-12:00")
