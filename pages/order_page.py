import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OrderPage(BasePage):
    NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")

    DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_HEADER = (By.XPATH, "//div[contains(@class,'Order_Header')]")
    RENTAL_DROPDOWN = (By.CLASS_NAME, "Dropdown-control")
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")

    SUBMIT_ORDER = (
        By.XPATH,
        "//div[contains(@class,'Order_Buttons')]//button[normalize-space()='Заказать']"
    )
    CONFIRM_ORDER = (By.XPATH, "//button[normalize-space()='Да']")
    SUCCESS_HEADER = (
        By.XPATH,
        "//*[contains(@class,'Order_ModalHeader') and contains(.,'Заказ оформлен')]"
    )

    @allure.step("Ввести значение в поле формы")
    def _type(self, locator, value):
        self.send_keys_to_element(locator, value)

    @allure.step("Заполнить первую часть формы заказа")
    def fill_customer_details(self, data):
        self._type(self.NAME, data["name"])
        self._type(self.SURNAME, data["surname"])
        self._type(self.ADDRESS, data["address"])

        metro = self.click_element(self.METRO_INPUT)
        metro.send_keys(data["metro"])

        metro_option = (
            By.XPATH,
            "//*[contains(@class,'Order_MetroDropdown__option') or "
            "contains(@class,'select-search__row')]"
            f"[normalize-space(.)='{data['metro']}']"
        )
        self.click_element(metro_option)

        self._type(self.PHONE, data["phone"])
        self.click_element(self.NEXT_BUTTON)

    @allure.step("Закрыть календарь выбора даты")
    def close_datepicker(self):
        self.click_element(self.RENTAL_HEADER)
        self.wait_until_invisible(
            (By.CSS_SELECTOR, ".react-datepicker-popper")
        )

    @allure.step("Заполнить вторую часть формы и отправить заказ")
    def fill_rental_details_and_submit(self, data):
        self.send_keys_to_element(self.DATE, data["date"])
        self.close_datepicker()

        self.click_element(self.RENTAL_DROPDOWN)
        rental_option = (
            By.XPATH,
            f"//div[contains(@class,'Dropdown-option') "
            f"and normalize-space()='{data['rental_period']}']"
        )
        self.click_element(rental_option)

        self.click_element((By.ID, data["color"]))
        self._type(self.COMMENT, data["comment"])
        self.click_element(self.SUBMIT_ORDER)
        self.click_element(self.CONFIRM_ORDER)

    @allure.step("Оформить заказ с тестовыми данными")
    def create_order(self, data):
        self.fill_customer_details(data)
        self.fill_rental_details_and_submit(data)

    @allure.step("Проверить успешное оформление заказа")
    def is_success_modal_visible(self):
        return self.find_visible_element(self.SUCCESS_HEADER).is_displayed()
