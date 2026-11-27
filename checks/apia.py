"""One clock tick in Apia. Run with Python 3.9+.

The Missing Friday • IANA tzdb 2025b • Pacific/Apia
https://github.com/eggert/tz/blob/2025b/australasia#L796-L800
The embedded public-domain TZif makes this check independent of the host tzdb.
"""

import base64
import io
import zlib
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ZONE_DATA = (
    b"eNoLicpMM2IgCBihGARCCGuRAmJ2EP0fCPJsTzKA6Imsf8D0rSQWC5Ain/nqG0C073TtByDar/ZR"
    b"Apj+270ARPuX84LFA9L+genABC2wfJDbAzA/2IEHzA9ROwTmh8q/A/PD2JaA+WH/L4D54c/awPyI"
    b"+5vA/MhjGWB+1P4pYH70+lYwHbNiA1g8tj8dzI/rmATmx+d7gvkJGSUPGJlYmFmY2VgxIQPDhgYG"
    b"oP/iGUBknAcDy///xQmMXP//pwYw8DEwbLvAIMTAcOQBo5iPbwiDrqGhsQGQBGFDBm1DYyA2YeCy"
    b"AbLsdA2NuQAHglhM"
)


def test_transition():
    records = io.BytesIO(zlib.decompress(base64.b64decode(ZONE_DATA)))
    zone = ZoneInfo.from_file(records, key="Pacific/Apia")
    instant = datetime.fromisoformat("2011-12-30T10:00:00+00:00")
    before = (instant - timedelta(seconds=1)).astimezone(zone)
    after = instant.astimezone(zone)
    assert before.isoformat() == "2011-12-29T23:59:59-10:00"
    assert after.isoformat() == "2011-12-31T00:00:00+14:00"


if __name__ == "__main__":
    test_transition()
    print("PASS  Pacific/Apia  2011-12-29T23:59:59-10:00 -> 2011-12-31T00:00:00+14:00")
