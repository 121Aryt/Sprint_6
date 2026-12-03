import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """Открывает Firefox для теста и закрывает его после завершения."""
    options = webdriver.FirefoxOptions()
    browser = webdriver.Firefox(options=options)
    browser.set_window_size(1440, 1000)
    browser.implicitly_wait(0)

    try:
        yield browser
    finally:
        browser.quit()
