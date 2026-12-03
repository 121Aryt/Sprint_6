import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class MainPage(BasePage):
    URL = "https://qa-scooter.praktikum-services.ru/"

    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    ORDER_BUTTONS = (By.XPATH, "//button[normalize-space()='Заказать']")

    SCOOTER_LOGO = (
        By.XPATH,
        "//a[contains(@class,'Header_LogoScooter') or "
        "contains(@class,'Header_Nav__logo') or @href='/']",
    )
    YANDEX_LOGO = (
        By.XPATH,
        "//a[contains(@class,'Header_LogoYandex') or "
        "contains(@class,'Header_Link__logo') or contains(@href,'yandex')]",
    )

    @allure.step("Открыть главную страницу Самоката")
    def open(self):
        self.open_url(self.URL)
        if self.find_elements(self.COOKIE_BUTTON):
            self.click_element(self.COOKIE_BUTTON)
        return self

    @allure.step("Открыть вопрос №{index} в блоке «Вопросы о важном»")
    def click_question(self, index):
        heading = (By.ID, f"accordion__heading-{index}")
        self.click_element(heading)

    @allure.step("Получить текст ответа на вопрос №{index}")
    def get_answer_text(self, index):
        panel = (By.ID, f"accordion__panel-{index}")
        return self.find_visible_element(panel).text.strip()

    @allure.step("Нажать кнопку «Заказать» с индексом {index}")
    def click_order_button(self, index):
        buttons = self.wait_for_elements(self.ORDER_BUTTONS)
        if index >= len(buttons):
            raise AssertionError(
                f"Найдено кнопок «Заказать»: {len(buttons)}. "
                f"Индекс {index} недоступен."
            )
        self.click_web_element(buttons[index])

    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(self.SCOOTER_LOGO)

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)
