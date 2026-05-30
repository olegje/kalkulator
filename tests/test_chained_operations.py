"""Browser-based tests for chained calculator operations (async state bug fix).

These tests use Playwright to verify the frontend JS behavior.
The real bug: 1+2+4 gave 36 instead of 7 because of async race conditions.
"""

import pytest
import subprocess
import time
import sys
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def server():
    """Start Flask server in background and yield the URL."""
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    proc = subprocess.Popen(
        [sys.executable, str(REPO_ROOT / "app.py")],
        cwd=REPO_ROOT,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    url = "http://localhost:5000"
    # Wait for server to be ready
    max_wait = 10
    for _ in range(max_wait):
        time.sleep(0.5)
        try:
            import urllib.request

            urllib.request.urlopen(url, timeout=2)
            break
        except Exception:
            continue
    else:
        proc.kill()
        pytest.fail("Flask server did not start in time")
    yield url
    proc.terminate()
    proc.wait(timeout=5)


@pytest.fixture
def page(server, browser):
    """Playwright page pointing at the calculator, tracking console errors."""
    context = browser.new_context()
    page = context.new_page()
    console_errors = []

    def on_console(msg):
        if msg.type == "error":
            console_errors.append(msg.text)

    page.on("console", on_console)
    page.goto(server)
    page.wait_for_selector("#calculator")
    page.console_errors = console_errors
    yield page
    context.close()


def click_button(page, label):
    """Click a calculator button by its text content."""
    page.locator(f"button:text-is('{label}')").click()


def get_display(page):
    """Read the display text content."""
    return page.locator("#display").text_content()


def assert_display(page, expected):
    """Assert display text, auto-waiting for up to 5s for the value to update."""
    import time
    deadline = time.time() + 5
    while time.time() < deadline:
        val = get_display(page)
        if val == expected:
            return
        page.wait_for_timeout(100)
    # Final assertion for clear error message
    assert get_display(page) == expected, (
        f"Timed out waiting for display to show {expected!r}"
    )


class TestChainedOperations:
    """Reproduce the async state race condition in chained operations."""

    def test_1_plus_2_plus_4_equals_7(self, page):
        """Regression: 1+2+4 should be 7, not 36."""
        click_button(page, "1")
        click_button(page, "+")
        click_button(page, "2")
        click_button(page, "+")
        click_button(page, "4")
        click_button(page, "=")
        assert_display(page, "7")

    def test_7_plus_5_equals_12(self, page):
        """Simple addition: 7+5=12."""
        click_button(page, "7")
        click_button(page, "+")
        click_button(page, "5")
        click_button(page, "=")
        assert_display(page, "12")

    def test_3_times_4_equals_12(self, page):
        """Simple multiplication: 3x4=12."""
        click_button(page, "3")
        click_button(page, "*")
        click_button(page, "4")
        click_button(page, "=")
        assert_display(page, "12")

    def test_10_minus_3_minus_2_equals_5(self, page):
        """Chained subtraction: 10-3-2=5."""
        click_button(page, "1")
        click_button(page, "0")
        click_button(page, "-")
        click_button(page, "3")
        click_button(page, "-")
        click_button(page, "2")
        click_button(page, "=")
        assert_display(page, "5")

    def test_chained_multiply(self, page):
        """Chained multiplication: 2x3x4=24."""
        click_button(page, "2")
        click_button(page, "*")
        click_button(page, "3")
        click_button(page, "*")
        click_button(page, "4")
        click_button(page, "=")
        assert_display(page, "24")

    def test_chained_add_subtract(self, page):
        """Mixed chained ops: 5+3-2=6."""
        click_button(page, "5")
        click_button(page, "+")
        click_button(page, "3")
        click_button(page, "-")
        click_button(page, "2")
        click_button(page, "=")
        assert_display(page, "6")


class TestConsoleAndBrowser:
    """Verify browser console is clean and all required test cases work."""

    def test_no_javascript_errors_in_console(self, page):
        """The calculator should have no JS errors."""
        assert page.console_errors == [], (
            f"JS console errors found: {page.console_errors}"
        )

    def test_verify_all_required_cases_end_to_end(self, page):
        """End-to-end verification of all required test cases from task spec."""
        # 1. 7+5=12
        click_button(page, "7")
        click_button(page, "+")
        click_button(page, "5")
        click_button(page, "=")
        assert_display(page, "12")

        click_button(page, "C")

        # 2. 1+2+4=7
        click_button(page, "1")
        click_button(page, "+")
        click_button(page, "2")
        click_button(page, "+")
        click_button(page, "4")
        click_button(page, "=")
        assert_display(page, "7")

        click_button(page, "C")

        # 3. 3x4=12
        click_button(page, "3")
        click_button(page, "*")
        click_button(page, "4")
        click_button(page, "=")
        assert_display(page, "12")

        click_button(page, "C")

        # 4. 10-3-2=5
        click_button(page, "1")
        click_button(page, "0")
        click_button(page, "-")
        click_button(page, "3")
        click_button(page, "-")
        click_button(page, "2")
        click_button(page, "=")
        assert_display(page, "5")
