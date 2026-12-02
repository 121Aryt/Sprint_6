import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MainPage:
    URL = "https://qa-scooter.praktikum-services.ru/"

    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    ORDER_BUTTONS = (By.XPATH, "//button[normalize-space()='Заказать']")
    SCOOTER_LOGO = (
        By.XPATH,
        "//a[contains(@class,'Header_LogoScooter') or contains(@class,'Header_Nav__logo') or @href='/']"
    )
    YANDEX_LOGO = (
        By.XPATH,
        "//a[contains(@class,'Header_LogoYandex') or contains(@class,'Header_Link__logo') or contains(@href,'yandex')]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step("Открыть главную страницу Самоката")
    def open(self):
        self.driver.get(self.URL)
        # Баннер cookies может отсутствовать, поэтому ожидаем его недолго.
        try:
            self.wait.until(EC.element_to_be_clickable(self.COOKIE_BUTTON)).click()
        except Exception:
            pass
        return self

    @allure.step("Открыть вопрос №{index} в блоке «Вопросы о важном»")
    def click_question(self, index):
        heading = (By.ID, f"accordion__heading-{index}")
        element = self.wait.until(EC.presence_of_element_located(heading))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        self.wait.until(EC.element_to_be_clickable(heading)).click()

    @allure.step("Получить текст ответа на вопрос №{index}")
    def get_answer_text(self, index):
        # На странице ответ расположен в панели аккордеона.
        panel = (By.ID, f"accordion__panel-{index}")
        element = self.wait.until(EC.visibility_of_element_located(panel))
        return element.text.strip()

    @allure.step("Нажать кнопку «Заказать» с индексом {index}")
    def click_order_button(self, index):
        buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.ORDER_BUTTONS)
        )
        if index >= len(buttons):
            raise AssertionError(f"Найдена только {len(buttons)} кнопок «Заказать», индекс {index} недоступен")
        button = buttons[index]
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", button)
        self.wait.until(lambda d: button.is_displayed() and button.is_enabled())
        button.click()

    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        self.wait.until(EC.element_to_be_clickable(self.SCOOTER_LOGO)).click()

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        self.wait.until(EC.element_to_be_clickable(self.YANDEX_LOGO)).click()
