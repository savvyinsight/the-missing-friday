# The Missing Friday

It's **Thursday, December 29, 2011, at 23:59:59** in Apia, Samoa. One second passes. Which date do you write down?

**[Play The Missing Friday](https://savvyinsight.github.io/the-missing-friday/)**

Play six real moments when a clock's next tick takes some thought. Choose an answer, turn the calendar back and forth, then take the case home as a Python regression test. Each exhibit has a permanent fragment link and a citation to the exact time-zone rules behind it.

[![The Apia exhibit shows a paper calendar set to December 29 beside three possible dates for the next second.](docs/preview.png)](https://savvyinsight.github.io/the-missing-friday/#apia)

## Play

Clone the museum and open `index.html` in your browser. The gallery, fonts, clock readings and test downloads all ship in the repository. You can play offline.

To serve it locally and share exhibit links on your own host, run these commands and open [the museum](http://localhost:8000/).

```sh
git clone https://github.com/savvyinsight/the-missing-friday.git
cd the-missing-friday
python3 -m http.server 8000 --bind 127.0.0.1
```

The exhibit index lets you jump anywhere. **Copy exhibit link** copies a URL that opens the same question for another visitor. When you open a local HTML file, **Copy exhibit ID** gives you the fragment for that puzzle. Your browser remembers the exhibits you explored.

## Take one tick into a test suite

Each download is a self-contained Python 3.9+ test with the corresponding historical zone record bundled inside. It works with the standard library even on a machine without system time-zone data. Run it directly or add its `test_transition` function and bundled data to your suite.

```sh
python3 checks/apia.py
```

| Exhibit | Local date on the clock | Python check |
| --- | --- | --- |
| Apia, Samoa | 29 December 2011 | [apia.py](checks/apia.py) |
| Lord Howe Island, Australia | 7 April 2024 | [lord-howe.py](checks/lord-howe.py) |
| Kathmandu, Nepal | 31 December 1985 | [kathmandu.py](checks/kathmandu.py) |
| Monrovia, Liberia | 6 January 1972 | [monrovia.py](checks/monrovia.py) |
| Kwajalein, Marshall Islands | 30 September 1969 | [kwajalein.py](checks/kwajalein.py) |
| Lisbon, Portugal | 27 September 1992 | [lisbon.py](checks/lisbon.py) |

## Verify the collection

```sh
python3 -m unittest discover -s tests -v
```

The tests run every downloadable file in an isolated Python process, check that each pair of local readings represents exactly one elapsed second, and compare the browser catalogue with its editable source. The pinned historical rules come from [IANA tzdb 2025b](https://data.iana.org/time-zones/releases/tzdata2025b.tar.gz).

CI also plays through all six exhibits at a mobile viewport and checks every offline download in Chromium. To repeat the walkthrough locally, install Playwright in a Python environment and run the browser check.

```sh
python -m pip install playwright==1.65.2
python -m playwright install --only-shell chromium
python tests/browser_smoke.py
```

## Contribute a clock change

Open an issue with a place, two adjacent UTC seconds and the relevant lines in the [pinned upstream source](https://github.com/eggert/tz/tree/2025b). A good question makes one assumption about local time easy to see.

To edit an exhibit, update [catalogue/exhibits.json](catalogue/exhibits.json). Rebuild its browser data and standalone tests with Python 3.9+ and the `zic` time-zone compiler. The generator checks the archive's SHA-256 and verifies each expected wall reading against the compiled zone before writing the outputs.

```sh
curl -fLO https://data.iana.org/time-zones/releases/tzdata2025b.tar.gz
python3 tools/pack.py tzdata2025b.tar.gz
python3 -m unittest discover -s tests -v
```

## Credits

Museum code and exhibit text are [MIT licensed](LICENSE). Bundled time-zone records come from the [public-domain IANA time-zone database](https://data.iana.org/time-zones/tz-link.html). The locally served typefaces are [Instrument Serif](assets/fonts/instrument-serif-LICENSE.txt) and [DM Sans](assets/fonts/dm-sans-LICENSE.txt), under the SIL Open Font License.
