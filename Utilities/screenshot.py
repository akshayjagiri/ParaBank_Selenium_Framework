from pathlib import Path

from datetime import datetime

import re


def capture_screenshot(driver, test_name):

    folder = Path("screenshots")

    folder.mkdir(parents=True,  exist_ok=True )

    safe_name = re.sub(r"[^A-Za-z0-9_.-]+","_",test_name)

    filename = ( f"{safe_name}_" f"{datetime.now():%Y%m%d_%H%M%S}.png")

    screenshot_path = folder / filename

    driver.save_screenshot(
        str(screenshot_path)
    )

    return str(screenshot_path)