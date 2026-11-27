"""One clock tick in Lisbon. Run with Python 3.9+.

The Missing Friday • IANA tzdb 2025b • Europe/Lisbon
https://github.com/eggert/tz/blob/2025b/europe#L2286-L2293
The embedded public-domain TZif makes this check independent of the host tzdb.
"""

import base64
import io
import zlib
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ZONE_DATA = (
    b"eNqN03swVFEcB/Dd1tZgZaOEpZZNoo31SGlqmpImw6ZhGzRJg5FKZTampmkasb0wBqVpUNZiNBt5"
    b"h0aRRyxFSEVeESJCUqTSnu/tr/7hnDn3c3+/37nn3jlnrujQ8QBr2oKN/m+QJlr4kRjlWKocnHll"
    b"O7KDZUiMH4wJIyY5nwqGf2oRJyfPwbuKCOTvXbKkEVPkjyaIUh9f1FOjRlCX7RpCnHb6DOJ0Hgfz"
    b"M1xlmC9njiMvH/JBnK3IhA8zeTBH6op67jUm4rwbJ2F+sDHyBeLrsPCACiy2doElmnWU86WwdFwO"
    b"y+qK8fyTkvvwaYoP8uV3IhFXJE7AZ+eDYGWgN6zy3A+rdzIxv2arAPHzbbdhrWcW8rXtPVDBaKGc"
    b"5ML6Pl/MayhyoxxN6yW+CHOm7KT242WCLWWV81Fio1iGemNNOdZpCtVBvSnrGPKv3CSUGamoN4tm"
    b"UG+OdkK+xTqA8gp1Xq1e1ai/diqCbfbNXOIbs0r4Vq8AvlNNp5xNgO3DV2FH+zn4XhEIO0u9YFe+"
    b"RErsloXCnvgA2BvuAT+I98E+X3vY72YOP+7mwAFrFhw0+g2HOGZY95O6PuWcOhwe+QVHOsbg5/pu"
    b"OPq4CY7JK+CXxDw4HimDExduwskTEvjVLwfvmXKXwm8OcXDaJhx+552FP7T94QzjIOXUXjjbv0VK"
    b"fh7WA3P8RBpJHLg8igU1JY6xRHaIHVzhbwq1RLpQW7iHTVxp8xPxKl5XGFFHuxGuZpRTTuVC3f5U"
    b"qNcaD/WrIiCnLAfvM8jC59AMk+PgmuhYrL/24mXIDRJDo8N+0NhFBHnbHeE6vh00MTCF61m60JTp"
    b"gO8znbaFGwZMoFmbDjSvWQY3Fs5Afvow3HSrA1pIGqBlSBkU+GdDK+92Nm0JffGd8d9YbFdZcAIT"
    b"na48az+cIJuugi1UVe4ql65BMjQt3Ou4CEU0D0d3ciFDGTk4kqHMqClTAlLjC20sNlsILK34QisB"
    b"uVP7CzZX0uI="
)


def test_transition():
    records = io.BytesIO(zlib.decompress(base64.b64decode(ZONE_DATA)))
    zone = ZoneInfo.from_file(records, key="Europe/Lisbon")
    instant = datetime.fromisoformat("1992-09-27T01:00:00+00:00")
    before = (instant - timedelta(seconds=1)).astimezone(zone)
    after = instant.astimezone(zone)
    assert before.isoformat() == "1992-09-27T01:59:59+01:00"
    assert after.isoformat() == "1992-09-27T02:00:00+01:00"
    assert (before.tzname(), after.tzname()) == ("WEST", "CET")


if __name__ == "__main__":
    test_transition()
    print("PASS  Europe/Lisbon  1992-09-27T01:59:59+01:00 -> 1992-09-27T02:00:00+01:00")
