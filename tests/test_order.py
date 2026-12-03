import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage


ORDER_DATA = [
    {
        "name": "Иван",
        "surname": "Иванов",
        "address": "Москва, улица Ленина, 1",
        "metro": "Сокольники",
        "phone": "+79991234567",
        "date": "05.12.2026",
        "rental_period": "трое суток",
        "color": "black",
        "comment": "Позвонить за час",
        "button_index": 0,
    },
    {
        "name": "Пётр",
        "surname": "Петров",
        "address": "Москва, улица Мира, 2",
        "metro": "Сокольники",
        "phone": "+79997654321",
        "date": "10.12.2026",
        "rental_period": "двое суток",
        "color": "grey",
        "comment": "Код домофона 123",
        "button_index": 1,
    },
]


@allure.feature("Заказ самоката")
class TestOrder:

    @pytest.mark.parametrize("data", ORDER_DATA)
    @allure.title(
        "Позитивное оформление заказа через кнопку №{data[button_index]}"
    )
    def test_order_positive_flow(self, driver, data):
        main_page = MainPage(driver).open()
        main_page.click_order_button(data["button_index"])

        order_page = OrderPage(driver)
        order_page.create_order(data)

        assert order_page.is_success_modal_visible(), (
            "Не появилось сообщение об успешном оформлении заказа"
        )
