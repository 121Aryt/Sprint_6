import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Базовый класс с общими действиями для всех страниц."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step("Открыть страницу по адресу {url}")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Найти элемент на странице")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти видимый элемент на странице")
    def find_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Найти все элементы на странице")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Дождаться появления элементов на странице")
    def wait_for_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Прокрутить страницу к элементу")
    def scroll_to_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    @allure.step("Нажать на элемент")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.scroll_to_element(element)

        try:
            element.click()
        except ElementClickInterceptedException:
            # Если центральную часть перекрывает изображение, кликаем по
            # свободной левой части того же элемента.
            left_offset = -element.size["width"] // 2 + 15
            ActionChains(self.driver).move_to_element_with_offset(
                element, left_offset, 0
            ).click().perform()

        return element

    @allure.step("Нажать на найденный элемент")
    def click_web_element(self, element):
        self.scroll_to_element(element)
        self.wait.until(
            lambda driver: element.is_displayed() and element.is_enabled()
        )
        try:
            element.click()
        except ElementClickInterceptedException:
            left_offset = -element.size["width"] // 2 + 15
            ActionChains(self.driver).move_to_element_with_offset(
                element, left_offset, 0
            ).click().perform()
        return element

    @allure.step("Ввести текст в поле")
    def send_keys_to_element(self, locator, value):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)
        return element

    @allure.step("Получить текущий адрес страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Дождаться перехода на адрес, содержащий {part}")
    def wait_for_url_contains(self, part):
        self.wait.until(lambda driver: part in driver.current_url)
        return self.driver.current_url

    @allure.step("Дождаться открытия главной страницы Самоката")
    def wait_for_url(self, url):
        self.wait.until(
            lambda driver: driver.current_url.rstrip("/") == url.rstrip("/")
        )
        return self.driver.current_url

    @allure.step("Получить идентификатор текущей вкладки")
    def get_current_window_handle(self):
        return self.driver.current_window_handle

    @allure.step("Переключиться на новую вкладку браузера")
    def switch_to_new_window(self, original_window):
        self.wait.until(
            lambda driver: any(
                handle != original_window for handle in driver.window_handles
            )
        )
        new_window = next(
            handle for handle in self.driver.window_handles
            if handle != original_window
        )
        self.driver.switch_to.window(new_window)
        self.wait.until(lambda driver: driver.current_url != "about:blank")
        return new_window

    @allure.step("Дождаться исчезновения элемента")
    def wait_until_invisible(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))
