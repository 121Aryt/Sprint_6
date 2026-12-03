import allure

from pages.main_page import MainPage


@allure.feature("Переходы по логотипам")
class TestLogos:

    @allure.title("Логотип Самоката возвращает на главную страницу")
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver).open()
        main_page.click_order_button(0)
        main_page.click_scooter_logo()

        actual_url = main_page.wait_for_url(MainPage.URL)
        assert actual_url.rstrip("/") == MainPage.URL.rstrip("/")

    @allure.title("Логотип Яндекса открывает главную страницу Дзена в новой вкладке")
    def test_yandex_logo_opens_dzen_in_new_tab(self, driver):
        main_page = MainPage(driver).open()
        original_window = main_page.get_current_window_handle()

        main_page.click_yandex_logo()
        main_page.switch_to_new_window(original_window)
        actual_url = main_page.wait_for_url_contains("dzen.ru")

        assert "dzen.ru" in actual_url, (
            f"Ожидался адрес главной страницы Дзена, получен: {actual_url}"
        )
