"""Play all six exhibits in Chromium using the same files as an offline visitor."""

import json
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]


def main():
    exhibits = json.loads((ROOT / "catalogue/exhibits.json").read_text(encoding="utf-8"))
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("MUSEUM_CHROMIUM"))
        page = browser.new_page(viewport={"width": 360, "height": 800})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto((ROOT / "index.html").as_uri())

        for exhibit in exhibits:
            expect(page.locator("#zone")).to_have_text(exhibit["zone"])
            choices = page.locator("#choices button")
            right = exhibit["choices"].index(exhibit["after"][:19])
            choices.nth((right + 1) % 3).click()
            expect(page.locator("#verdict")).to_contain_text("Your guess")
            page.locator("#retry").click()
            choices.nth(right).click()
            expect(page.locator("#verdict")).to_contain_text("Correct")
            expect(page.locator("#clock")).to_have_text(exhibit["after"][11:19])
            page.locator("#toggle-clock").click()
            expect(page.locator("#clock")).to_have_text(exhibit["before"][11:19])

            with page.expect_download() as result:
                page.locator("#download").click()
            filename = exhibit["slug"] + ".py"
            assert result.value.suggested_filename == filename
            assert result.value.path().read_bytes() == (ROOT / "checks" / filename).read_bytes()
            assert page.evaluate("document.documentElement.scrollWidth === innerWidth")
            page.locator("#next").click()

        expect(page.locator("#progress")).to_have_text("6 of 6 explored")
        page.reload()
        expect(page.locator("#progress")).to_have_text("6 of 6 explored")
        page.goto((ROOT / "index.html").as_uri() + "#monrovia")
        expect(page.locator("#zone")).to_have_text("Africa/Monrovia")
        assert not errors, errors
        browser.close()
    print("All six exhibits passed the offline browser walkthrough.")


if __name__ == "__main__":
    main()
