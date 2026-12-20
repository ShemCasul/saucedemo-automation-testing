"""Shared test data and helper functions."""
import os
import shutil
import uuid
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCREENSHOT_DIR = ROOT / "screenshots"

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
ALL_PRODUCTS = [
    BACKPACK,
    BIKE_LIGHT,
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
]
CUSTOMER = ("Juan", "Cruz", "1000")
TAX_RATE = 0.08


SUBMISSION_DIR = ROOT.parent / "SCREENSHOTS"  # exists only in the submission folder


def _show_whole_page(driver):
    """Scroll to the top and stretch the window so the full page is visible."""
    driver.execute_script("window.scrollTo(0, 0)")
    height = driver.execute_script("return document.documentElement.scrollHeight")
    width = driver.get_window_size()["width"]
    driver.set_window_size(width, min(max(height, 900), 3000))


def take_screenshot(driver, name, unique=True):
    """Save a screenshot in screenshots/.

    unique=True  -> timestamped name (safe for parallel runs)
    unique=False -> fixed name <name>.png, replaced on every run
                    (also copied to ../SCREENSHOTS when that folder exists)
    """
    SCREENSHOT_DIR.mkdir(exist_ok=True)
    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)
    if unique:
        worker = os.getenv("PYTEST_XDIST_WORKER", "main")
        stamp = f"{datetime.now():%Y%m%d_%H%M%S}_{uuid.uuid4().hex[:6]}"
        filename = f"{safe}_{worker}_{stamp}.png"
    else:
        filename = f"{safe}.png"

    try:
        size = driver.get_window_size()
        _show_whole_page(driver)
    except Exception:
        size = None
    path = SCREENSHOT_DIR / filename
    driver.save_screenshot(str(path))
    if size:
        try:
            driver.set_window_size(size["width"], size["height"])
        except Exception:
            pass

    if not unique and SUBMISSION_DIR.is_dir():
        shutil.copy(path, SUBMISSION_DIR / filename)
    return path
