"""One clock tick in Kathmandu. Run with Python 3.9+.

The Missing Friday • IANA tzdb 2025b • Asia/Kathmandu
https://github.com/eggert/tz/blob/2025b/asia#L2993-L2997
The embedded public-domain TZif makes this check independent of the host tzdb.
"""

import base64
import io
import zlib
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ZONE_DATA = (
    b"eNoLicpMM2IgCBihGARCCGthAmJmIBb4DwQLP9W2gATlJAxWMAJl/P+AeL4RDCwMDAF3GLh8fEMY"
    b"tA1MjQ1ApIkpA5cNmLbTNbUyMeUCAHB4E6Y="
)


def test_transition():
    records = io.BytesIO(zlib.decompress(base64.b64decode(ZONE_DATA)))
    zone = ZoneInfo.from_file(records, key="Asia/Kathmandu")
    instant = datetime.fromisoformat("1985-12-31T18:30:00+00:00")
    before = (instant - timedelta(seconds=1)).astimezone(zone)
    after = instant.astimezone(zone)
    assert before.isoformat() == "1985-12-31T23:59:59+05:30"
    assert after.isoformat() == "1986-01-01T00:15:00+05:45"


if __name__ == "__main__":
    test_transition()
    print("PASS  Asia/Kathmandu  1985-12-31T23:59:59+05:30 -> 1986-01-01T00:15:00+05:45")
