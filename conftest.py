import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """Запускает Firefox и закрывает его после каждого теста."""
    options = webdriver.FirefoxOptions()
    browser = webdriver.Firefox(options=options)
    browser.set_window_size(1440, 1000)
    browser.implicitly_wait(0)

    yield browser

    browser.quit()
