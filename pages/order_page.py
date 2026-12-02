import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class OrderPage:
    NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")

    DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_DROPDOWN = (By.CLASS_NAME, "Dropdown-control")

    # Заголовок находится выше календаря и не перекрывается всплывающим окном.
    RENTAL_HEADER = (
        By.XPATH,
        "//div[contains(@class,'Order_Header') and normalize-space()='Про аренду']"
    )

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

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def _type(self, locator, value):
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        field.send_keys(value)

    @allure.step("Заполнить первую часть формы заказа")
    def fill_customer_details(self, data):
        self._type(self.NAME, data["name"])
        self._type(self.SURNAME, data["surname"])
        self._type(self.ADDRESS, data["address"])

        metro = self.wait.until(EC.element_to_be_clickable(self.METRO_INPUT))
        metro.click()
        metro.send_keys(data["metro"])

        metro_option = (
            By.XPATH,
            f"//*[contains(@class,'select-search__row') "
            f"and contains(normalize-space(.),'{data['metro']}')]"
        )
        self.wait.until(EC.element_to_be_clickable(metro_option)).click()

        self._type(self.PHONE, data["phone"])
        self.wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON)).click()

    @allure.step("Заполнить вторую часть формы и отправить заказ")
    def fill_rental_details_and_submit(self, data):
        date_field = self.wait.until(EC.element_to_be_clickable(self.DATE))
        date_field.clear()
        date_field.send_keys(data["date"])

        # Кликаем по заголовку «Про аренду» над календарём.
        # Это обычный клик Selenium, который снимает фокус с поля даты.
        header = self.wait.until(EC.element_to_be_clickable(self.RENTAL_HEADER))
        header.click()

        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".react-datepicker-popper")
            )
        )

        rental_dropdown = self.wait.until(
            EC.element_to_be_clickable(self.RENTAL_DROPDOWN)
        )
        rental_dropdown.click()

        rental_option = (
            By.XPATH,
            f"//div[contains(@class,'Dropdown-option') "
            f"and normalize-space()='{data['rental_period']}']"
        )
        self.wait.until(EC.element_to_be_clickable(rental_option)).click()

        color_locator = (By.ID, data["color"])
        self.wait.until(EC.element_to_be_clickable(color_locator)).click()

        self._type(self.COMMENT, data["comment"])

        submit = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_ORDER))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", submit
        )
        submit.click()

        self.wait.until(EC.element_to_be_clickable(self.CONFIRM_ORDER)).click()

    @allure.step("Оформить заказ с тестовыми данными")
    def create_order(self, data):
        self.fill_customer_details(data)
        self.fill_rental_details_and_submit(data)

    @allure.step("Проверить успешное оформление заказа")
    def is_success_modal_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SUCCESS_HEADER)
        ).is_displayed()