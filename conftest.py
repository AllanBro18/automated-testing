import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://demo.us.espocrm.com/?l=en_US"
VALID_USERNAME   = "admin"
VALID_PASSWORD   = "admin"


def get_chrome_options():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--log-level=3")
    return options


def _make_driver():
    """
    Build a Chrome WebDriver, trying multiple strategies:
      1. selenium-manager (Selenium ≥ 4.6) — downloads driver automatically
      2. webdriver-manager (pip install webdriver-manager)
      3. chromedriver already on PATH
    """
    options = get_chrome_options()

    # Strategy 1 – Selenium ≥ 4.6 auto-management (no explicit Service needed)
    try:
        drv = webdriver.Chrome(options=options)
        return drv
    except Exception:
        pass

    # Strategy 2 – webdriver-manager
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        svc = Service(ChromeDriverManager().install())
        drv = webdriver.Chrome(service=svc, options=options)
        return drv
    except Exception:
        pass

    # Strategy 3 – chromedriver on PATH
    import shutil
    cd_path = shutil.which("chromedriver")
    if cd_path:
        svc = Service(cd_path)
        drv = webdriver.Chrome(service=svc, options=options)
        return drv

    raise RuntimeError(
        "No chromedriver found. Install it with:\n"
        "  pip install webdriver-manager\n"
        "  or: brew install chromedriver / apt install chromium-driver"
    )


@pytest.fixture(scope="function")
def driver():
    """Fresh browser instance per test."""
    drv = _make_driver()
    drv.implicitly_wait(5)
    yield drv
    drv.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Driver already authenticated in EspoCRM."""
    driver.get(BASE_URL)
    time.sleep(4)

    # If the demo auto-logged us in, the navbar is already there
    if driver.find_elements(By.CSS_SELECTOR, ".navbar, #header, nav.navbar"):
        yield driver
        return

    # Otherwise fill the login form
    wait = WebDriverWait(driver, 20)
    try:
        user_field = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR,
             "input[name='username'], #field-userName, input[autocomplete='username']")
        ))
        user_field.clear()
        user_field.send_keys(VALID_USERNAME)

        pass_field = driver.find_element(
            By.CSS_SELECTOR, "input[type='password'], input[name='password']"
        )
        pass_field.clear()
        pass_field.send_keys(VALID_PASSWORD)

        btn = driver.find_element(
            By.CSS_SELECTOR,
            "button[type='submit'], .btn-login, #btn-login, button.btn-primary"
        )
        btn.click()
        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, ".navbar, .app-body, #header")
        ))
    except Exception:
        pass   # demo may auto-login before we reach the form

    yield driver
