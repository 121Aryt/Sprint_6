import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage


@allure.feature("Переходы по логотипам")
class TestLogos:

    @allure.title("Логотип Самоката возвращает на главную страницу")
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver).open()
        main_page.click_scooter_logo()

        WebDriverWait(driver, 10).until(lambda d: d.current_url.rstrip("/") == MainPage.URL.rstrip("/"))
        assert driver.current_url.rstrip("/") == MainPage.URL.rstrip("/")

    @allure.title("Логотип Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_opens_dzen_in_new_tab(self, driver):
        main_page = MainPage(driver).open()
        original_window = driver.current_window_handle

        main_page.click_yandex_logo()

        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
        new_window = next(handle for handle in driver.window_handles if handle != original_window)
        driver.switch_to.window(new_window)
        WebDriverWait(driver, 15).until(lambda d: d.current_url != "about:blank")

        assert "dzen.ru" in driver.current_url or "ya.ru" in driver.current_url, (
            f"Ожидался переход на Дзен, фактический URL: {driver.current_url}"
        )
